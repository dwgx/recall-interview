/* Dependency-free contract checks. This uses a DOM test double, not a browser.
   Run: node docs/tests/verify-site.mjs
   It does not prove layout, screen-reader behavior, or real clipboard support. */
import assert from 'node:assert/strict';
import { readFileSync, existsSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const html = readFileSync(resolve(root, 'index.html'), 'utf8');
const css = readFileSync(resolve(root, 'assets/styles.css'), 'utf8');
const code = readFileSync(resolve(root, 'assets/app.js'), 'utf8');
const fixtureCode = readFileSync(resolve(root, 'assets/demo-data.js'), 'utf8');
const elements = [];
let activeElement = null;
let clipboardText = null;
let selectedNode = null;
let generatedBlob = null;
let downloadLink = null;

class Element {
  constructor(tag, attributes = {}) {
    this.tagName = tag.toUpperCase();
    this.attributes = { ...attributes };
    this.dataset = {};
    this.listeners = {};
    this.textContent = '';
    this.hidden = 'hidden' in attributes;
    this.value = attributes.value || '';
    this.id = attributes.id || '';
    this.children = [];
    for (const [key, value] of Object.entries(attributes)) {
      if (key.startsWith('data-')) this.dataset[key.slice(5).replace(/-([a-z])/g, (_, char) => char.toUpperCase())] = value;
    }
    this.classNames = new Set((attributes.class || '').split(/\s+/).filter(Boolean));
    this.classList = { toggle:(name, enabled) => enabled ? this.classNames.add(name) : this.classNames.delete(name) };
  }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return this.attributes[name] ?? null; }
  addEventListener(name, handler) { (this.listeners[name] ||= []).push(handler); }
  async emit(name, extra = {}) {
    const event = { target:this, defaultPrevented:false, preventDefault(){this.defaultPrevented=true;}, ...extra };
    for (const handler of this.listeners[name] || []) await handler(event);
    return event;
  }
  click() { if (this.tagName === 'A' && this.download) downloadLink = this; return this.emit('click'); }
  focus() { activeElement = this; }
  appendChild(child) { this.children.push(child); }
  remove() {}
}

for (const match of html.matchAll(/<([a-z][\w:-]*)(\s[^<>]*?)?>/gi)) {
  const attributes = {};
  for (const attr of (match[2] || '').matchAll(/([^\s=/>]+)(?:\s*=\s*"([^"]*)")?/g)) attributes[attr[1]] = attr[2] ?? '';
  elements.push(new Element(match[1], attributes));
}
const idMap = new Map();
for (const element of elements) {
  if (!element.id) continue;
  assert(!idMap.has(element.id), `Duplicate HTML id: ${element.id}`);
  idMap.set(element.id, element);
}
const document = {
  documentElement:elements.find(element => element.tagName === 'HTML'),
  body:elements.find(element => element.tagName === 'BODY'),
  title:'',
  getElementById(id) { assert(idMap.has(id), `Missing DOM target: ${id}`); return idMap.get(id); },
  querySelectorAll(selector) {
    const match = selector.match(/^\[([^\]]+)\]$/);
    assert(match, `Unsupported test selector: ${selector}`);
    return elements.filter(element => match[1] in element.attributes);
  },
  querySelector(selector) {
    assert.equal(selector, 'meta[name="description"]');
    return elements.find(element => element.tagName === 'META' && element.attributes.name === 'description');
  },
  createElement(tag) { return new Element(tag); },
  createRange() { return {selectNodeContents(node){selectedNode=node;}}; }
};
const window = {
  getSelection:() => ({removeAllRanges(){},addRange(){}}),
  setTimeout:() => 1
};
const navigator = {clipboard:{async writeText(value){clipboardText=value;}}};
const url = {createObjectURL(blob){generatedBlob=blob;return 'blob:synthetic-test';},revokeObjectURL(){}};
const context = vm.createContext({window,document,navigator,Blob,URL:url,clearTimeout(){},console});
vm.runInContext(fixtureCode,context,{filename:'demo-data.js'});
vm.runInContext(code,context,{filename:'app.js'});
const data = window.RecallDemo;
const snapshot = () => JSON.parse(JSON.stringify(window.RecallInterviewDemo.getSnapshot()));
const get = id => document.getElementById(id);
const modeButtons = elements.filter(element => element.dataset.mode);
const anchorButtons = elements.filter(element => element.dataset.anchor);

assert.deepEqual(Object.keys(data.translations['zh-CN']).sort(), Object.keys(data.translations.en).sort(), 'Translation dictionaries must match');
for (const locale of ['zh-CN','en']) {
  for (const element of elements) {
    for (const key of [element.dataset.i18n,element.dataset.i18nAria].filter(Boolean)) {
      assert.equal(typeof data.translations[locale][key],'string',`Missing ${locale} translation: ${key}`);
    }
  }
}
assert.equal(snapshot().demo_metadata.locale,'zh-CN','Chinese is the default');
assert.equal(snapshot().mode,'recall');
const defaultSnapshot=snapshot();
let combinations=0;
for (const locale of ['zh-CN','en']) {
  if (snapshot().demo_metadata.locale !== locale) await get('language-toggle').click();
  const originals=JSON.stringify(snapshot().records);
  for (const anchor of data.anchors) {
    await anchorButtons.find(element => element.dataset.anchor === anchor).click();
    for (const mode of data.modes) {
      await get(`mode-${mode}`).click();
      for (const persona of data.personas) {
        get('persona').value=persona;
        await get('persona').emit('change');
        const current=snapshot();
        assert.equal(current.mode,mode);
        assert.equal(current.persona,persona);
        assert.equal(current.demo_metadata.selected_anchor,anchor);
        assert.equal(current.demo_metadata.locale,locale);
        assert.equal(current.demo_metadata.synthetic,true);
        assert.equal(JSON.stringify(current.records),originals,'Changing controls must not rewrite sources');
        assert.equal(modeButtons.filter(button => button.getAttribute('aria-selected') === 'true').length,1);
        assert.equal(anchorButtons.filter(button => button.getAttribute('aria-pressed') === 'true').length,1);
        assert.equal(get('demo-output').getAttribute('aria-labelledby'),`mode-${mode}`);
        const questions=(current.example.public_reply.match(/[?？]/g) || []).length;
        assert(questions<=1,'At most one visible question');
        if (mode !== 'recall' || anchor === 'time') {
          assert.equal(questions,0);
          assert.equal(current.example.next_question,null);
          assert.equal(current.example.question_target,null);
        } else {
          assert.equal(questions,1);
          assert(current.example.public_reply.includes(current.example.next_question));
        }
        if (mode === 'pause') {
          assert.equal(current.example.anchor_refs.length,0);
          assert.equal(current.example.updates.length,0);
        }
        assert.equal(!get('creative-addition').hidden,mode === 'create');
        assert.equal(current.claims.filter(claim => claim.origin === 'creative_addition').length,mode === 'create' ? 1 : 0);
        for (const claim of current.claims) {
          if (claim.origin === 'creative_addition') { assert.equal(claim.source_refs.length,0); continue; }
          assert(claim.source_refs.length>0);
          for (const ref of claim.source_refs) {
            const record=current.records.find(item => item.id === ref.record_id);
            assert(record && record.text.includes(ref.quote),'Every source reference must match a record exactly');
            for (const qualifier of claim.qualifiers) assert(record.text.includes(qualifier),'Qualifiers must be verbatim');
          }
        }
        for (const ref of current.example.anchor_refs) assert(current.records.find(item => item.id === ref.record_id).text.includes(ref.quote));
        assert.equal(current.relations.length,1);
        assert.equal(current.relations[0].kind,'narration_order','The demo must not assert experienced chronology');
        assert.equal(current.relations[0].source_refs[0].record_id,'U4');
        combinations++;
      }
    }
  }
}
await get('mode-recall').click();
assert.equal((await get('mode-recall').emit('keydown',{key:'ArrowRight'})).defaultPrevented,true);
assert.equal(snapshot().mode,'organize');
assert.equal(activeElement.id,'mode-organize');
await get('mode-organize').emit('keydown',{key:'End'});
assert.equal(snapshot().mode,'pause');
await get('mode-pause').emit('keydown',{key:'Home'});
assert.equal(snapshot().mode,'recall');
await get('mode-recall').emit('keydown',{key:'ArrowLeft'});
assert.equal(snapshot().mode,'pause');
await get('reset-demo').click();
assert.equal(snapshot().mode,'recall');
assert.equal(snapshot().persona,'calm-investigator');
assert.equal(snapshot().demo_metadata.selected_anchor,'scene');
assert.equal(snapshot().demo_metadata.locale,'en','Reset keeps the chosen language');
await get('copy-prompt').click();
assert.equal(clipboardText,data.locales.en.prompt);
assert.equal(get('copy-status').textContent,data.locales.en.copySuccess);
delete navigator.clipboard;
await get('copy-prompt').click();
assert.equal(selectedNode,get('skill-prompt'));
assert.equal(get('copy-status').textContent,data.locales.en.copyFallback);
await get('mode-create').click();
const downloadEvent=await get('download-demo').emit('click');
assert.equal(downloadEvent.defaultPrevented,true);
assert.equal(downloadLink.download,'recall-interview-synthetic-en-create.json');
const exported=JSON.parse(await generatedBlob.text());
assert.equal(exported.demo_metadata.synthetic,true);
assert.equal(exported.example.updates[0].origin,'creative_addition');

assert(!/<(?:input|textarea|form)\b|contenteditable/i.test(html),'No private-content entry surface');
assert(!/\b(?:fetch|XMLHttpRequest|WebSocket|EventSource|localStorage|sessionStorage|indexedDB|sendBeacon)\b/.test(code),'No API calls or persistent interaction storage');
assert(!/@import|url\(\s*['"]?https?:/i.test(css),'No remote CSS dependencies');
assert(css.includes('prefers-reduced-motion'),'Reduced-motion support');
assert(css.includes(':focus-visible'),'Visible keyboard focus');
assert(html.includes('class="skip-link"'),'Skip navigation');
for (const element of elements.filter(item => item.tagName === 'SCRIPT')) assert(element.attributes.src?.startsWith('./assets/'),'Scripts must be local');
for (const element of elements.filter(item => item.attributes.href?.startsWith('#'))) {
  const target=element.attributes.href.slice(1);
  if (target) assert(idMap.has(target),`Missing in-page link target: ${target}`);
}

// --write-fixture refreshes the no-JavaScript download with the known default demo.
if (process.argv.includes('--write-fixture')) writeFileSync(resolve(root,'assets/synthetic-session.json'),JSON.stringify(defaultSnapshot,null,2)+'\n','utf8');
for (const element of elements) {
  for (const attribute of ['src','href']) {
    const value=element.attributes[attribute];
    if (value?.startsWith('./')) assert(existsSync(resolve(root,value)),`Missing local asset: ${value}`);
  }
}
const fixture=JSON.parse(readFileSync(resolve(root,'assets/synthetic-session.json'),'utf8'));
assert.deepEqual(fixture,defaultSnapshot,'No-JavaScript download must match the initial demo');
console.log(JSON.stringify({status:'passed',combinations,locales:2,checks:['source references','verbatim uncertainty qualifiers','question limits','mode boundaries','persona invariance','language coverage','tab keyboard events','reset','clipboard success and fallback','synthetic JSON download','local assets','no API or persistent storage'],limitations:['DOM test double; no browser layout validation','No automated accessibility or real clipboard certification']},null,2));
