(function () {
  "use strict";
  const data = window.RecallDemo;
  if (!data) return;
  const state = {locale:"zh-CN",anchor:"scene",mode:"recall",persona:"calm-investigator"};
  const personaKeys = {"calm-investigator":"persona.calm","warm-listener":"persona.warm","precise-recorder":"persona.precise"};
  const byId = id => document.getElementById(id);
  const modeButtons = Array.from(document.querySelectorAll("[data-mode]"));
  const anchorButtons = Array.from(document.querySelectorAll("[data-anchor]"));
  const text = (id, value) => { byId(id).textContent = value; };
  let copyTimer;

  function getExample() {
    const locale = data.locales[state.locale];
    const anchor = locale.anchors[state.anchor];
    const source = {record_id:anchor.record,quote:locale.records[Number(anchor.record.slice(1))-1]};
    let reply, question = null, creative = null, basis, sourceLabel, sourceRefs = [source], action;
    if (state.mode === "recall") {
      reply = anchor.replies[state.persona];
      question = anchor.questions[state.persona];
      basis = anchor.basis;
      sourceLabel = `${anchor.record} · ${anchor.label}`;
      action = question ? "elaborate" : "reflect";
    } else if (state.mode === "organize") {
      reply = `${locale.organizeIntro[state.persona]}\n\n${anchor.summary}`;
      basis = locale.organizeBasis;
      sourceLabel = `${anchor.record} · ${anchor.label}`;
      action = "summarize";
    } else if (state.mode === "create") {
      reply = `${locale.createIntro[state.persona]}\n\n${anchor.summary}`;
      creative = anchor.creative;
      basis = locale.createBasis;
      sourceLabel = `${anchor.record} · ${locale.createSource}`;
      action = "propose";
    } else {
      reply = locale.pause[state.persona];
      basis = locale.pauseBasis;
      sourceLabel = locale.pauseSource;
      sourceRefs = [];
      action = "defer";
    }
    return {reply,question,creative,basis,sourceLabel,sourceRefs,action,questionTarget:question ? anchor.questionTarget : null};
  }

  function render(announce = false) {
    const strings = data.translations[state.locale];
    const locale = data.locales[state.locale];
    const anchor = locale.anchors[state.anchor];
    const example = getExample();
    document.documentElement.lang = state.locale;
    document.title = locale.title;
    document.querySelector('meta[name="description"]').content = locale.description;
    document.querySelectorAll("[data-i18n]").forEach(element => {
      const value = strings[element.dataset.i18n];
      if (typeof value === "string") element.textContent = value;
    });
    document.querySelectorAll("[data-i18n-aria]").forEach(element => {
      const value = strings[element.dataset.i18nAria];
      if (typeof value === "string") element.setAttribute("aria-label",value);
    });
    const languageToggle = byId("language-toggle");
    languageToggle.textContent = state.locale === "zh-CN" ? "EN ↗" : "中文 ↗";
    languageToggle.lang = state.locale === "zh-CN" ? "en" : "zh-CN";
    languageToggle.setAttribute("aria-label",state.locale === "zh-CN" ? "Switch to English" : "切换为简体中文");
    modeButtons.forEach(button => {
      const selected = button.dataset.mode === state.mode;
      button.setAttribute("aria-selected",String(selected));
      button.tabIndex = selected ? 0 : -1;
    });
    anchorButtons.forEach(button => {
      const selected = button.dataset.anchor === state.anchor;
      button.setAttribute("aria-pressed",String(selected));
      button.classList.toggle("is-selected",selected);
    });
    byId("persona").value = state.persona;
    byId("demo-output").setAttribute("aria-labelledby",`mode-${state.mode}`);
    byId("demo-output").dataset.activeMode = state.mode;
    text("source-id",anchor.record);
    text("source-quote",locale.records[Number(anchor.record.slice(1))-1]);
    text("source-note",anchor.note);
    text("reply-persona",strings[personaKeys[state.persona]]);
    text("reply-mode",locale.modeDescriptions[state.mode]);
    text("reply-text",example.reply);
    text("reply-basis",example.basis);
    text("reply-source",example.sourceLabel);
    text("creative-text",example.creative || "");
    byId("creative-addition").hidden = !example.creative;
    text("question-count",state.mode === "create" ? locale.creativeCount : state.mode === "pause" ? locale.pauseCount : example.question ? locale.questionOne : locale.questionNone);
    text("skill-prompt",locale.prompt);
    if (announce) text("demo-announcement",locale.announcement(strings[`anchor.${state.anchor}.label`],strings[`mode.${state.mode}`],strings[personaKeys[state.persona]]));
  }

  function snapshot() {
    const locale = data.locales[state.locale];
    const example = getExample();
    const records = locale.records.map((record,index) => ({id:`U${index+1}`,speaker:"user",text:record,source_timestamp:null,reply_to:null,correction_of:[]}));
    const claims = data.anchors.map(key => {
      const a = locale.anchors[key];
      return {id:a.claim,text:a.summary,origin:a.origin,source_refs:[{record_id:a.record,quote:records.find(r => r.id === a.record).text}],qualifiers:[...a.qualifiers]};
    }).sort((a,b) => a.id.localeCompare(b.id));
    if (example.creative) claims.push({id:"A1",text:example.creative,origin:"creative_addition",source_refs:[],qualifiers:[]});
    return {
      schema_version:"1.0",mode:state.mode,persona:state.persona,
      demo_metadata:{synthetic:true,locale:state.locale,selected_anchor:state.anchor,generation:"prewritten_offline_rules",notice:state.locale === "zh-CN" ? "所有材料均为合成示例，不是真实访谈记录，也不用于测量回忆准确率。" : "All material is synthetic. This is not a real interview record or a measurement of recall accuracy."},
      records,claims,
      relations:[{from:"C1",to:"C2",kind:"narration_order",origin:"reported_experience",source_refs:[{record_id:"U4",quote:records[3].text}]}],
      example:{mode:state.mode,persona:state.persona,action:example.action,public_reply:example.reply + (example.creative ? `\n\n[creative_addition]\n${example.creative}` : ""),next_question:example.question,question_target:example.questionTarget,anchor_refs:example.sourceRefs,updates:example.creative ? [{origin:"creative_addition",text:example.creative,source_refs:[]}] : []}
    };
  }

  modeButtons.forEach(button => {
    button.addEventListener("click",() => {state.mode=button.dataset.mode;render(true);});
    button.addEventListener("keydown",event => {
      const keys = ["ArrowRight","ArrowLeft","Home","End"];
      if (!keys.includes(event.key)) return;
      event.preventDefault();
      const current = modeButtons.indexOf(button);
      const next = event.key === "Home" ? 0 : event.key === "End" ? modeButtons.length-1 : (current + (event.key === "ArrowRight" ? 1 : -1) + modeButtons.length) % modeButtons.length;
      state.mode = modeButtons[next].dataset.mode;
      render(true);
      modeButtons[next].focus();
    });
  });
  anchorButtons.forEach(button => button.addEventListener("click",() => {state.anchor=button.dataset.anchor;render(true);}));
  byId("persona").addEventListener("change",event => {
    if (!data.personas.includes(event.target.value)) return;
    state.persona=event.target.value;
    render(true);
  });
  byId("language-toggle").addEventListener("click",() => {
    state.locale=state.locale === "zh-CN" ? "en" : "zh-CN";
    clearTimeout(copyTimer);
    text("copy-status","");
    render(true);
  });
  byId("reset-demo").addEventListener("click",() => {
    state.anchor="scene";state.mode="recall";state.persona="calm-investigator";
    render();
    text("demo-announcement",data.locales[state.locale].resetNotice);
  });
  byId("copy-prompt").addEventListener("click",async () => {
    const locale = data.locales[state.locale];
    clearTimeout(copyTimer);
    try {
      if (!navigator.clipboard || !navigator.clipboard.writeText) throw new Error("Clipboard unavailable");
      await navigator.clipboard.writeText(locale.prompt);
      text("copy-status",locale.copySuccess);
    } catch (_) {
      const selection = window.getSelection();
      if (selection) {
        const range = document.createRange();
        range.selectNodeContents(byId("skill-prompt"));
        selection.removeAllRanges();
        selection.addRange(range);
        text("copy-status",locale.copyFallback);
      } else text("copy-status",locale.copyFailed);
    }
    copyTimer=window.setTimeout(() => text("copy-status",""),12000);
  });
  byId("download-demo").addEventListener("click",event => {
    event.preventDefault();
    const blob = new Blob([JSON.stringify(snapshot(),null,2)+"\n"],{type:"application/json;charset=utf-8"});
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href=url;
    link.download=`recall-interview-synthetic-${state.locale}-${state.mode}.json`;
    document.body.appendChild(link);
    link.click();
    link.remove();
    window.setTimeout(() => URL.revokeObjectURL(url),1000);
    text("demo-announcement",data.locales[state.locale].downloadNotice);
  });
  // Public read-only access makes the deterministic examples inspectable.
  window.RecallInterviewDemo = Object.freeze({getSnapshot:() => JSON.parse(JSON.stringify(snapshot()))});
  render();
}());
