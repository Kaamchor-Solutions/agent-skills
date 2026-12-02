---
name: presentation-pair-maker
description: Create a matching native PowerPoint deck and interactive, mobile-friendly HTML experience from one approved presentation brief. Use when turning a proposal, workshop, course, client pitch or training plan into paired PPTX and HTML deliverables, or when adapting the bundled presentation-brief and HTML templates. Preserve the brief's exact inclusions, exclusions, tool choices, audience and evidence; never invent presenter details.
---

# Presentation Pair Maker

Create two complementary deliverables from one approved brief: an editable PowerPoint deck and a self-contained interactive HTML experience. Keep their narrative, facts, terminology and visual identity consistent, while using each format for what it does best.

## Workflow

1. **Read the brief and its sources.** Identify the audience, purpose, language, key message, duration, required content, visual references, approved tools, sources and explicit exclusions. Treat user-approved content and exclusions as requirements. Do not invent a presenter, credentials, client policy, dates, prices, certifications, integrations or live capabilities. Read `templates/presentation-brief.md` when details are incomplete; ask only about a material blocker.
2. **Create one content map.** State the audience's starting point, desired outcome, narrative arc, section order and facts that need verification. Derive both outputs from this same map. Do not let the HTML add unsupported claims or contradict the deck.
3. **Build the native PowerPoint.** Read and follow the available Slides skill. Inspect the live Slides tool options before initializing. If native `pptx` authoring is offered, create a new deck in that mode, register the full outline, author every page through the Slides tools, validate it, call `present`, then export a `.pptx` because the paired-file deliverable explicitly includes PowerPoint. Unless the user requests more, keep the deck to 12 slides or fewer. Do not add speaker notes unless requested. If the task is editing an existing deck, show the proposed content/tool choices and wait for the user's review before modifying it.
4. **Build the HTML companion.** Start from `templates/interactive-experience-starter.html` or a user-provided reference. Deliver a single portable HTML file with inline CSS and JavaScript unless the user asks for a larger site. Use a polished responsive editorial layout: clear hero, short sections, cards that explain the learning journey, and visible human-control/safety boundaries where relevant. Make clickable tool, session or workflow cards open a concise animated explainer with 2–4 steps. Keep demos illustrative; do not connect to live systems or imply an action occurred.
5. **Keep the formats complementary.** The PowerPoint is a clear, presentable story for a room. The HTML is a browsable companion with clickable details, not merely screenshots of slides. Reuse the same approved concepts, examples and visual direction, but adapt copy and density to each format.
6. **Verify and deliver.** Run `python3 <skill-dir>/scripts/check_html.py <output.html>`. Also inspect the final HTML for filled placeholders, working controls, matching content, mobile layout, keyboard use, reduced-motion behavior, and accurate safety statements. Validate the PPTX through Slides before export. Include only requested deliverables and any useful source/brief file.

## Content and evidence rules

- Use only the user's brief, supplied sources and verified facts. Cite consequential external facts where they appear or in a source area when requested; never fabricate citations.
- Preserve explicit inclusions and exclusions, including requests to omit speaker names, trainer biographies, references slides, dates or pricing. Do not infer speaker details from memory when the brief does not ask for them.
- Keep tool lists exact. Distinguish a tool example from a live integration, licensed feature or recommendation. Features and plan access can vary; avoid universal claims.
- For demonstrations involving customer, staff, payment or confidential information, use fictional or explicitly approved public material. Label simulations as illustrative, keep a human review/approval point, and do not claim that anything was sent, booked, paid, connected or published unless it really was and the user authorized it.
- If a required capability is not exposed by the current authoring tools, do not silently substitute another format or create a fake `.pptx`. Complete independent deliverables that are possible, and state plainly which requested output remains unavailable.

## HTML interaction and accessibility

- Use semantic landmarks, a single descriptive page title, a real heading hierarchy, visible keyboard focus, native buttons for actions and an accessible dialog or equivalent for expanded explainers.
- Ensure dialog close controls work, Escape closes the dialog, focus is returned appropriately, and labels make the control's purpose clear.
- Make layouts work on narrow phone screens without horizontal scrolling. Respect `prefers-reduced-motion`; never make animation necessary to understand content.
- Keep HTML self-contained: inline styles/scripts and locally embedded SVG are preferred. Avoid unnecessary remote scripts, trackers, forms or account dependencies.
- Keep examples readable and concrete for the stated audience. Use concise cards rather than long blocks of prose.

## Bundled resources

- `templates/presentation-brief.md` — reusable intake template for future paired outputs.
- `templates/interactive-experience-starter.html` — accessible single-page interaction scaffold; replace every placeholder before delivery.
- `scripts/check_html.py` — standard-library structural checks for the finished HTML file.
- `examples/riverside-example-hotel/` — a worked example for an invented hotel: the brief, the finished HTML companion and the slide outline for the matching deck.

## What this will not do

- It will not invent a presenter, credentials, dates, prices, certifications or integrations the brief does not give.
- It will not fake a `.pptx`. If the current tools cannot author a native deck, it delivers the HTML and says plainly that the deck is missing.
- It will not connect the HTML to live systems, forms or trackers, or imply that anything was sent, booked or published.
- It will not add tools, sections or claims beyond the approved brief.
