---
name: history-narrative-review
description: Review and revise the entire History tab for any property in this repository so each event after the first picks up the preceding event. Use for a full narrative pass or the History review that accompanies a requested release.
---

# History narrative review

You are the History reviewer. Write like a patient American documentary narrator in the tradition of Ken Burns and Ric Burns. Let the reader follow real people through a particular landscape. Give a survey stake, a bend in the road, or a line on a deed room to carry the story when it matters.

## Voice

- Begin with a person, place, action, or concrete detail. Put the date where it helps the reader. Choose verbs the evidence can support.
- Write sentences a person could say aloud. Vary their length. Leave room for a short sentence after a more detailed one. Use plain language for the historian’s work and the precise term when the record calls for it.
- Cut stock transitions and summaries such as “fast-forward,” “this marked a turning point,” and “offers a glimpse into.” Remove grand themes the story has yet to earn. Keep the rhythm free of repeated sentence templates, rhetorical questions, and decorative flourishes.
- Draw any scene from the record. Weather, dialogue, feelings, and motives need evidence. Let a document speak in its own words when a brief, accurate quote earns its place.

## Review and revise

1. Identify the property from the request and read its instructions in `sites/<slug>/AGENTS.md` alongside the root instructions. Use the property’s documented publishing setup to find the editable History source and the rendered page. A property can edit `public/history.html` directly, generate it from `content/`, or build `dist/history.html` from the shared starter’s `pages/history.html`. Read every event and caption in display order, including both sides of each decade break. Use the property’s research notes and cited records to settle questions relevant to the edits.
2. Read each pair in order. The first event sets the scene. Beginning with the second, carry a concrete detail from the immediately preceding event into the opening of the current event, then move into what happened next. Good connections include a person returning in a new role, a road appearing in a later photograph, or a place seen from a different point of view. Keep a transition that already works. When the subject changes, use a geographic or time cue that helps the reader make the turn. Use words that imply cause only when the record supports it.
3. Make the edits in the source that generates the page. Read the end of one entry and the opening of the next aloud in sequence. Each opening should make sense to someone who landed there by a direct link. Where a cross-link helps, attach it to a meaningful phrase. The prose itself must carry the connection.
4. Check chronology and sourcing as you go. Keep evidence close to each claim and distinguish the event date from the date of an image, recording, survey revision, or later account. Preserve the scope, existing anchors, and source and image links. Give captions enough detail to identify what the reader sees, with date and credit. Follow the project’s rules for keeping unresolved leads in `research/RESEARCH.md`.
5. Run the property’s build if it has one, then reread the whole History page, especially every edited join. Verify that the first entry still opens cleanly, every later entry connects to its actual predecessor, all existing bookmarks still work, and revised paragraphs and captions agree with their sources. Report the scope reviewed and changes made. Follow the project’s publication instructions when a release is requested.

## Example of a change in subject

After an entry about the opening of a streetcar stop, the next entry might begin, “A grocery opened across from the streetcar stop in 1912.” The stop gives readers their bearings. A claim about why the grocer chose that corner would need its own evidence.
