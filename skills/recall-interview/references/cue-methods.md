# Optional cue methods

Use this reference when a person wants structure or a chosen fragment is difficult to express. It is an adaptable interviewing aid, not a validated memory-recovery protocol. Preserve the current mode, language, existing account and chosen focus.

## Match the aid to the difficulty

| Present difficulty | A useful offer | What may remain unresolved |
|---|---|---|
| A fragment is hard to put into sentences | Keep the person's short words or spoken fragment; follow one word they choose | Meaning, grammar, event boundaries |
| Spatial relations are hard to describe | Their rough sketch or a few text regions containing only reported items | Distance, scale, connections and missing areas |
| Several events are mixed together | Separate event cards; connect only a reported local order | Global chronology, exact time, overlap |
| A period is hard to place | One personally known stage or event as an anchor, optionally a second relevant life domain | Dates, empty periods, duration |
| People, actions and speech are mixed | Separate person labels from action/speech cards, then use stated links | Identity, speaker, whether two labels refer to one person |
| An authorized old note or photo is available | Let the person choose one relevant record and inspect it | Whether it evokes a recollection at all |
| The person just knew something | Record that knowing in their terms | A visual scene, a voice or an explanation |

Do not present this table as a checklist to complete. A natural offer can be brief: 可以先把你刚提到的几个地方分开记，连接关系先留空。 Offer only when it fits the user's request. Declining the aid ends that line.

## Use one anchor at a time

1. Preserve the wording that is already available. If saving is authorized, retain a version before introducing a new cue; otherwise keep the distinction in the conversation without claiming a save.
2. Name one existing anchor or accept the person's choice. A cue can be a word, an incomplete diagram, an event already reported, or an authorized record. Do not supply a list of plausible missing details.
3. Give the person room to describe what comes to mind. A question is optional. Do not require closing eyes, reliving a scene, adopting another person's viewpoint, or generating all sensory modalities.
4. Update only what the person supplies. Your grouping is a working organization, not a newly discovered event relation. Preserve their correction even when it makes the map less tidy.
5. Stop after no result or a request to move on. A second phrasing of the same cue is still another exposure, not independent corroboration.

Self-generated cues and reporting formats have useful results in some studies, but comparisons differ. No fixed number of keywords, mandatory reverse order, or complete life calendar is established as optimal for this Skill. See the dated evidence notes below.

## Scene, time and people views

**Scene view.** A region may be a single label. Preserve disconnected regions if their relationship is unknown. A user may describe adjacency without seeing an image. Drawing quality does not measure memory quality. Use the person's drawing or their dictated labels; a generated detailed picture would add new content.

**Time view.** Separate when the person reported a fragment from when its events happened. Cards can stay unordered. Record local relations such as before, after, overlap or unknown only when supported. A life-grid is an optional way to compare a few personally relevant domains; blank cells do not request invented events. Public holidays or historical events may be considered only as explicitly proposed external anchors, never silently inserted into a life history.

**People view.** A temporary label is enough. Store words/actions separately from their attribution. Unknown speakers can stay unknown. A relationship graph does not establish motive, hierarchy, personality or truth. Do not infer relationships from proximity in the account.

**Reported knowing.** A report such as I knew that X is useful as stated. It does not require evidence of how the knowledge was presented inside the experience. Separately ask about its basis only when relevant to the person's goal, without prescribing an answer.

## Use of existing photos, notes and other records

The user must have authorized access to the material. A research task is not permission to search a private photo library or correspondence. Use only the needed material, not an unsolicited dossier.

Keep the prior account, the identity of the viewed cue, the exposure order/time if available, and the subsequent report distinct. Unavailable times stay null. Source material can itself be mistaken or ambiguous; a timestamp in a file is not automatically an event time.

Possible outcomes are independent:

- **Clearer expression:** the person can describe or arrange something they already reported.
- **Newly reported recollection:** the person says an additional memory came to mind. This is still a report, not a verified recovery.
- **Information from a record:** the person learns a date, name or other detail without remembering it. This can fulfill the task.
- **Inference:** the person or assistant reasons from clues. Attribute the inference to its author.
- **No change:** nothing further is available. Do not score this as a failure to cooperate.

Do not require a formal outcome label from the person. If the distinction matters, a natural single-target question is enough, such as 看过这条记录以后，你自己这边有什么变化？ Do not ask again when the answer already makes the source clear.

The separate [cue-map.example.json](../assets/cue-map.example.json) demonstrates provenance, unknown relations and a record-derived date. Its shape is an illustrative sidecar, not a production storage standard or a supported input to validate_session.py.

## Examples of useful next turns

All examples here are synthetic.

**User:** “我只剩下展厅、走廊、唱片这些词，顺序不知道。先帮我分区。”

**Assistant:** “先这样暂存：地点片段有展厅、走廊；物件片段有唱片。它们是否相连、先后怎样都留空。这只是按你已有的词分组。”

**User:** “照片背面写着周五，但我自己完全不记得是哪天。”

**Assistant:** “日期的线索来自照片背面的文字；你自己的日期回忆仍然是空的。可以把这两条一起保留。”

**User:** “还是没有新东西，先停。”

**Assistant:** “好，先停在这里。”

The exact phrasing is not mandatory. Do not repeat these invented anchors in a real interview unless the user supplied them.

## Scientific basis and limits — 2026-12-09

These are independently authored design rules. The sources did not test this combined AI workflow, and most studied waking events rather than dreams.

- Dando, Wilcock & Milne (2009), [10.1002/acp.1451](https://doi.org/10.1002/acp.1451): abstract reports useful self-drawn sketch support in a filmed-event task; no inference about AI-generated imagery. Reading: original abstract and author institution record.
- Gabbert, Hope & Fisher (2009), [10.1007/s10979-008-9146-8](https://doi.org/10.1007/s10979-008-9146-8): a self-administered reporting package; its sketch content was not included in Experiment 1 scoring and Experiment 2 did not have an early free-recall control. Reading: all indexed main text; not every publisher table.
- Hope, Mullis & Gabbert (2013), [10.1016/j.jarmac.2013.01.002](https://doi.org/10.1016/j.jarmac.2013.01.002): timelines supported complex event reporting in studied conditions. Reading: abstract and author method page, not full statistics.
- Hope et al. (2019), [10.1037/lhb0000329](https://doi.org/10.1037/lhb0000329): conversation timelines/person descriptions improved some reporting outcomes; pooled errors also increased. A relation graph was part of a package, not separately isolated. Reading: targeted original methods/results, pooled analysis and discussion.
- Belli, Shay & Stafford (2001), [10.1086/320037](https://doi.org/10.1086/320037), with [2005 erratum](https://doi.org/10.1093/poq/nfi013): event-history calendars had mixed indicator-level results; two moving-agreement tests were weakened by correction. Reading: original abstract plus complete erratum, not the full main tables.
- Rowland et al. (2019), [10.1186/s40594-019-0186-z](https://doi.org/10.1186/s40594-019-0186-z), and Wieczorek et al. (2020), [10.1111/pere.12305](https://doi.org/10.1111/pere.12305): methods for visible, revisable life-grids/calendars. These implementation papers are not efficacy trials. Reading: substantial targeted sections of Rowland; Wieczorek preprint opening/selected excerpts plus official abstract.
- Sellen et al. (2007), [10.1145/1240624.1240636](https://doi.org/10.1145/1240624.1240636): photographic cues can support both reported remembering and knowing about the past; free-report truth was not independently verified in full. Reading: original design, tasks, principal results and discussion.
- Carter & Mankoff (2005), [10.1145/1054972.1055098](https://doi.org/10.1145/1054972.1055098): small diary-method studies illustrate useful media cues, ambiguity and recording burden. Reading: targeted original methods/results and annotation discussion, not every background passage.

For baseline evidence, self-generated cue comparisons, licensing and dream-report limits, use [evidence-and-reuse.md](evidence-and-reuse.md). Community practices are hypotheses about usability, not independent proof of recovery accuracy.
