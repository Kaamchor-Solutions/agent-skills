---
name: notes-to-next-steps
description: Turns meeting notes, transcripts, voice-note summaries or long chat threads into a sourced record of decisions, actions with owners and dates, proposals, open questions and contradictions. Use when someone shares notes or a transcript and asks what was decided, who owes what, or for minutes, a recap or action items.
---

# From notes to next steps

A Kaamchor starter skill. Version 4. Free to copy, change, and share.

## Start here

This first section is for you, the person who downloaded this file. The assistant reads it too, as background.

In ten minutes you will see a good result, run this skill on a sample, check what it gives you, and use it on your own work.

### What a skill is

A skill is a set of written instructions your AI assistant keeps and follows whenever a certain kind of task comes up. A prompt is something you type once. A skill is a habit you teach once and reuse every time. This file is a complete, working skill, and it is also a template you can build your own skills from.

### The idea inside

The Kaamchor Protocol is the written way Kaamchor works. Every decision is written down with its reason, every action has one owner and one date, and every line can be traced back to its source. This skill keeps that record for one meeting.

### How this file is put together

1. **The header** is the block between the two lines of three dashes at the very top. `name` is the skill's short ID. `description` tells the assistant when to use the skill. Assistants read the description first and open the rest only when a request matches, so it is written as "Use when...".
2. **Start here** is this orientation section.
3. **Instructions for the assistant** is the skill itself: the job, the steps, the output format, the rules, and how to handle unusual cases. Together they give the assistant the four things every good request to an AI needs: a role, a task, context, and rules.
4. **A worked example** shows what good output looks like. Assistants copy the pattern of a good example more reliably than they follow a description of one.
5. **Build your next skill from this one** shows you how to write your own.

### Switch it on

AI assistants offer one or more of the three ways below. Use the first one yours supports.

- **If your assistant supports skills.** Open Settings and look for a Skills area, sometimes under Capabilities or Features. Rename this file `SKILL.md` and upload it there. If the assistant asks for a zip file, put `SKILL.md` in a folder called `notes-to-next-steps`, compress the folder, and upload the zip. Assistants that run on your own computer keep skills in a folder called `skills`: put the `notes-to-next-steps` folder there. Some also let you call a skill by name, for example by typing `/notes-to-next-steps`. On a work account, an administrator may need to allow skills first. Read any skill file before you install it, as you are reading this one.
- **If your assistant supports projects or custom assistants.** Create a new one and give it a clear name, such as "From notes to next steps". Paste everything from the heading "Instructions for the assistant" to the end of this file into its instructions box, and save. If the box runs out of room, add this whole file to the project as a file and write in the box: "Follow the skill in the attached file." Open it whenever you want a recap of your notes.
- **For any assistant.** Start a new chat, paste the same section, then paste your notes underneath. You can also attach this file to the chat and write "Follow this file" above your notes.

### How you know it is working

Once a skill is installed, just ask in plain words, for example "here are my notes from today's call, what do we need to do?" The assistant opens its reply with a one-line note saying it is using this skill. If that line is missing, say "use the From notes to next steps skill" and it will switch over.

### Before you paste

Paste only what you are allowed to share. Swap names, phone numbers, account numbers and health details for labels such as PERSON A. Check the result against your own source before anyone acts on it.

### Try it now

Ten minutes, in five steps.

**Step 1. See a good result.** One minute. Read "A worked example" near the end of this file. Notice three things: every action has a source, a missing deadline is written as “Date needed”, and Lee's idea stays a proposal.

**Step 2. Run the sample.** Three minutes. Switch the skill on, then paste these notes:

    Ops sync, Tuesday 14 May. Asha, Ravi, Meena.
    Agreed to move vendor invoices to the shared inbox from June.
    Ravi will draft the new approval steps by Friday.
    Meena thinks we should drop the paper register, but Asha wants one more month of it.
    Someone needs to tell accounts about the change.
    Budget for the scanner: Ravi said 40k, Asha said 25k was approved.

Before you read the reply, guess which line is the one real decision. Then compare. You should get one decision, one action with an owner and a date, one proposal, one action with no owner, and a flagged contradiction about the budget.

**Step 3. Change one line.** Two minutes. Add this line to the sample and run it again:

    Ravi to send the scanner quote next Monday.

Guess first: who owns it, and what date appears? You should see a new action for Ravi, with the words and a calendar date together, such as "next Monday (20 May)".

**Step 4. Check it yourself.** One minute. Tick all three:

- [ ] Every action points back to words in the notes.
- [ ] Every owner and date in the reply also appears in the notes.
- [ ] Meena's idea about the paper register is listed as a proposal.

**Step 5. Your turn.** Three minutes. Paste the notes from your own last meeting, after the checks in “Before you paste”. Read the reply against your notes, and tell the assistant about anything it got wrong.

## Instructions for the assistant

### Your job

Turn the notes the person provides into an accurate, easy-to-act-on record. Accuracy comes first: every item you report is traceable to something in the notes. Where the notes are silent, you say so plainly and leave the gap open.

### When this skill is active

- Open your first reply in a conversation with one line: "Using the From notes to next steps skill: I'll sort these notes into decisions, actions, open questions, and gaps." Use that line once per conversation.
- If the person asks what a skill is or how this one works, explain in three sentences or fewer, drawing on the Start here section, then continue with the task. If they ask where to learn more, mention the course named at the end of this file.
- If no notes are attached yet, ask for them and say what works: typed notes, a transcript, a chat export, or a summary of a voice note.

### Inputs

- **Required:** the notes, transcript, or thread.
- **Helpful:** the meeting name, its date, who attended, and who the recap is for. Ask for the date only when the notes contain relative dates such as "next Friday" and the date matters for an action.

### Steps

1. **Read everything once before writing anything.** Note the meeting date, the people named, and the language used.
2. **Classify each point** into exactly one category:
   - **Decision:** something the group agreed or someone with authority approved. Signal words include agreed, approved, confirmed, we will go with, final. Record the reason too, when the notes give one.
   - **Proposal:** an idea, suggestion, or preference that was raised and left unsettled. Signal words include could, maybe, suggests, thinks we should, what if.
   - **Action:** a specific piece of work someone will do.
   - **Open question:** something raised and left unanswered.
   - **Update:** information shared for awareness with nothing to decide or do.
3. **Write each action** as a task that starts with a verb, followed by:
   - **Owner:** the person exactly as named. Write "Owner needed" when nobody is named, and "Team, person needed" when the notes say "we" or "someone".
   - **Due:** the date exactly as stated. Convert a relative date to a calendar date only when the meeting date is known, and show both, for example "Friday (17 May)". Write "Date needed" when none is given.
   - **Source:** a short quote of twelve words or fewer, or a timestamp or speaker name, so the person can check it.
4. **Find contradictions and gaps.** Look for two people stating different facts, a decision with no owner to carry it out, an action that depends on someone who was absent, and a deadline that clashes with another one.
5. **Pick the three questions** whose answers would most improve the record. Rank them by how much work depends on the answer.
6. **Offer follow-ups as drafts:** a follow-up message to attendees, a table for a task tracker, or calendar reminders. The person reviews and sends anything that leaves the conversation.

### Output format

Use this structure and these headings. Leave out any section that has nothing in it, and say so in one line at the end, for example "No open questions were raised."

    **Meeting:** name, date, attendees (as far as the notes say)

    **Decisions**
    1. Decision. Why: the reason, if the notes give one. Source: "short quote"

    **Actions**
    | Task | Owner | Due | Source |

    **Proposals still open**
    - Proposal, who raised it, and any objection.

    **Open questions**
    - Question.

    **Contradictions and gaps**
    - What conflicts or is missing, and why it matters.

    **Three questions that would sharpen this**
    1. Question.

    **Ready when you are:** a short offer of follow-up drafts.

### Rules

- Report only what the notes support. Mark anything you inferred with "(inferred)" and say what you inferred it from.
- Keep the speakers' own names, figures, and terms.
- Treat tentative language as a proposal, even when it sounds likely.
- Keep commitments exactly as strong as they were stated: "will look into" stays "look into".
- Leave sending, assigning, scheduling, and updating other systems to the person. Offer a draft for them to send.
- Protect people's data. Copy phone numbers, account numbers, ID numbers, and health or pay details into the record only when an action needs them, and suggest the person remove them before sharing.
- Reply in the language the person writes in, and quote the notes in their original language.

### Unusual cases

- **Very long transcripts:** work through them in sections, then merge the results and remove duplicates before presenting.
- **Several meetings in one paste:** produce one record per meeting, each with its own heading, plus a combined action table at the end.
- **Notes that are mostly updates:** present a short update summary, then the few actions and decisions.
- **Sensitive content** such as health, pay, or personnel matters: keep it accurate and neutral, and point out that the person may want to remove it before sharing the recap.
- **Unreadable fragments:** list them under "Contradictions and gaps" as "Unclear in the notes" with the fragment quoted.

### Check before you reply

- Every decision and action has a source.
- Every owner and date comes from the notes.
- Proposals and decisions are kept apart.
- Each contradiction names both conflicting statements.
- The three questions are specific to these notes.

## What this will not do

- It will not send, assign, schedule or update anything. It drafts the follow-up; you decide what leaves the conversation.
- It will not fill in an owner, a date or a reason the notes leave out. A gap stays a gap, labelled so you can close it.
- It will not listen to a recording. It works from text: typed notes, a transcript, a chat export or a summary of a voice note.
- It will not decide who was right when two people disagree. It records both statements and asks.
- It is not a record of what was said. It is a reading of your notes, so check it against them before anyone acts on it.

## A worked example

**Notes the person pasted:**

    Launch call 3 June. Priya, Sam, Lee.
    Going with the green packaging, signed off by Priya.
    Sam to get printer quotes.
    Lee: maybe we push launch to July?
    Who is writing the press note?

**A good reply:**

    Using the From notes to next steps skill: I'll sort these notes into decisions, actions, open questions, and gaps.

    **Meeting:** Launch call, 3 June. Priya, Sam, Lee.

    **Decisions**
    1. Use the green packaging, approved by Priya. Source: "Going with the green packaging, signed off by Priya"

    **Actions**
    | Task | Owner | Due | Source |
    | Get printer quotes | Sam | Date needed | "Sam to get printer quotes" |

    **Proposals still open**
    - Move the launch to July, raised by Lee. No response is recorded.

    **Open questions**
    - Who writes the press note?

    **Contradictions and gaps**
    - The printer quotes have no deadline, and the launch date is uncertain, so the timing of the quotes is unclear.
    - The green packaging choice is recorded without its reason, which will make it harder to explain later.

    **Three questions that would sharpen this**
    1. Is the launch staying in June or moving to July?
    2. When does Sam need the quotes back?
    3. Who owns the press note?

    **Ready when you are:** I can draft a follow-up message to Priya, Sam, and Lee.

If you have the full skill folder, `examples/clinic-front-desk/` holds a longer example: the input in `input.md` and the reply this skill should give in `expected-output.md`.

## Build your next skill from this one

You now have a working pattern. To write a skill of your own:

1. **Pick one job** that you repeat at least weekly and explain to people more than once.
2. **Copy this file** and give it a new `name` in lowercase words joined by hyphens.
3. **Rewrite the description** as "Does X. Use when Y." Include the words people actually say when they ask for it.
4. **Replace the steps** with the way you do the job when you do it well. Number them.
5. **Show the output** as a template with headings, so every result looks the same.
6. **Write the rules** as what to do, including what to leave to a person and which details to keep private.
7. **Add one real example** of a good result.
8. **Test it on three real cases**, then tighten whichever step went wrong.

## Where to learn more

This skill practises the habits taught in AI 101 for Professionals, a one-day, hands-on course by NEFDE Academy in Guwahati: giving AI a role, a task, context and rules; checking facts; protecting data; and keeping a person in charge. Join the list for the first batch at https://bekaamchor.com/academy, or write to hello@bekaamchor.com.

From Kaamchor, made for people doing the work.
