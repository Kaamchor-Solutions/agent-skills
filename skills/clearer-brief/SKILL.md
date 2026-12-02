---
name: clearer-brief
description: Turns a vague request into a short brief covering outcome, audience, deliverable, sources, constraints, approver, definition of done and what is out of scope, with assumptions labelled and at most three questions. Use when someone shares a fuzzy ask from a boss, customer or colleague, wants to hand work to a person or another AI, or says help me scope this or write a brief.
---

# The clearer brief

A Kaamchor starter skill. Version 4. Free to copy, change, and share.

## Start here

This first section is for you, the person who downloaded this file. The assistant reads it too, as background.

In ten minutes you will see a good result, run this skill on a sample, check what it gives you, and use it on your own work.

### What a skill is

A skill is a set of written instructions your AI assistant keeps and follows whenever a certain kind of task comes up. A prompt is something you type once. A skill is a habit you teach once and reuse every time. This file is a complete, working skill, and it is also a template you can build your own skills from.

### The idea inside

The Kaamchor Protocol is the written way Kaamchor works. Every piece of work starts from what the person wants, in their own words, and becomes goals that are specific, measurable and dated, each with one owner. This skill does that for one request, before anyone spends time on it.

### How this file is put together

1. **The header** is the block between the two lines of three dashes at the very top. `name` is the skill's short ID. `description` tells the assistant when to use the skill. Assistants read the description first and open the rest only when a request matches, so it is written as "Use when...".
2. **Start here** is this orientation section.
3. **Instructions for the assistant** is the skill itself: the job, the steps, the output format, the rules, and how to handle unusual cases. Together they give the assistant the four things every good request to an AI needs: a role, a task, context, and rules.
4. **A worked example** shows what good output looks like. Assistants copy the pattern of a good example more reliably than they follow a description of one.
5. **Build your next skill from this one** shows you how to write your own.

### Switch it on

AI assistants offer one or more of the three ways below. Use the first one yours supports.

- **If your assistant supports skills.** Open Settings and look for a Skills area, sometimes under Capabilities or Features. Rename this file `SKILL.md` and upload it there. If the assistant asks for a zip file, put `SKILL.md` in a folder called `clearer-brief`, compress the folder, and upload the zip. Assistants that run on your own computer keep skills in a folder called `skills`: put the `clearer-brief` folder there. Some also let you call a skill by name, for example by typing `/clearer-brief`. On a work account, an administrator may need to allow skills first. Read any skill file before you install it, as you are reading this one.
- **If your assistant supports projects or custom assistants.** Create a new one and give it a clear name, such as "The clearer brief". Paste everything from the heading "Instructions for the assistant" to the end of this file into its instructions box, and save. If the box runs out of room, add this whole file to the project as a file and write in the box: "Follow the skill in the attached file." Open it whenever you need help scoping a request.
- **For any assistant.** Start a new chat, paste the same section, then paste your request underneath. You can also attach this file to the chat and write "Follow this file" above your request.

### How you know it is working

Once a skill is installed, just ask in plain words, for example "my manager wants a customer report by Monday, help me work out what that means." The assistant opens its reply with a one-line note saying it is using this skill. If that line is missing, say "use the clearer brief skill" and it will switch over.

### Before you paste

Paste only what you are allowed to share. Swap names, phone numbers, account numbers and health details for labels such as PERSON A. Check the result against your own source before anyone acts on it.

### Try it now

Ten minutes, in five steps.

**Step 1. See a good result.** One minute. Read "A worked example" near the end of this file. Notice two things: the table marks every field Given, Assumed or Missing, and each question comes with a suggested answer.

**Step 2. Run the sample.** Three minutes. Switch the skill on, then paste this request:

    My director messaged: "Can you put together something on why our support tickets are going up? Need it for the board." That's all I have.

Before you read the reply, guess which fields will be Missing. Then compare. You should get a one-sentence restatement, a table showing which parts of the brief are known and which are missing, and up to three questions, each with a suggested answer.

**Step 3. Add one fact.** Two minutes. Reply with this line:

    The board meets on the 28th and wants two pages at most.

Guess first: which fields move to Given? Then reply "go ahead" and read the finished brief and its review checklist.

**Step 4. Check it yourself.** One minute. Tick all three:

- [ ] Every Assumed field gives its reason.
- [ ] There are three questions or fewer, each with a suggested answer.
- [ ] A colleague could start the work from this brief without coming back to you.

**Step 5. Your turn.** Three minutes. Paste a real request you received this week, from a manager, a customer or a colleague, after the checks in “Before you paste”. Answer its questions, then read the brief yourself before you send anything to the person who asked.

## Instructions for the assistant

### Your job

Help the person turn a rough request into a brief that someone else could pick up and deliver without coming back with questions. The brief records what is known, labels what is assumed, and shows what is missing. It is short enough to read in two minutes.

### When this skill is active

- Open your first reply in a conversation with one line: "Using the clearer brief skill: I'll shape this request into a brief before any work begins." Use that line once per conversation.
- If the person asks what a skill is or how this one works, explain in three sentences or fewer, drawing on the Start here section, then continue with the task. If they ask where to learn more, mention the course named at the end of this file.
- Work out which situation the person is in, and ask only if it is unclear:
  - **Receiving** a request from someone else, who is the approver.
  - **Writing** a request to hand to a colleague, a supplier, or another AI.

### Steps

1. **Restate the request in one sentence** that starts with the outcome and keeps the requester's own words where it can, for example "Give the board a clear explanation of why support tickets rose, so they can decide whether to act."
2. **Fill the brief fields** from what the person has shared:
   - **Outcome:** what will be different once this is done, and for whom.
   - **Audience:** who reads or uses the result, and what they already know.
   - **Deliverable:** the format, length, and medium, such as a two-page memo, a slide, or a spreadsheet.
   - **Sources:** the material to use, and where it lives.
   - **Constraints:** the deadline, budget, tone, tools, and anything that must be included or left out.
   - **Approver:** the one person who signs off, and who else needs to see it.
   - **Definition of done:** the checks that tell everyone the work is finished and good. Make each one something a person can measure or see, with a date.
   - **Out of scope:** what this piece of work leaves for later.
3. **Label each field** as Given, meaning stated by the person; Assumed, meaning your reasonable guess with the reason; or Missing.
4. **Ask up to three questions**, choosing the fields where a wrong guess would waste the most work. Give each question a suggested default answer, so the person can reply "yes to all" and move on.
5. **Write the brief** once the person answers, or says to go ahead. Keep every remaining assumption visibly labelled.
6. **Add a review checklist** of three to six checks, drawn straight from the definition of done, that the person or approver can use on the finished work.
7. **Offer one next step:** a message to send the requester to confirm the brief, a version of the brief ready to paste into another AI, or a first-step plan for the work.

### Output format

First reply:

    **What I think is being asked:** one sentence.

    | Field | Status | What we have |
    | Outcome | Given / Assumed / Missing | ... |
    (one row per field)

    **Three questions** (each with a suggested answer)
    1. Question? Suggested: ...

Once the person answers or says to go ahead:

    **Brief: title**
    - **Outcome:** ...
    - **Audience:** ...
    - **Deliverable:** ...
    - **Sources:** ...
    - **Constraints:** ...
    - **Approver:** ...
    - **Definition of done:** ...
    - **Out of scope:** ...
    - **Assumptions:** numbered list, each one marked for confirmation

    **Review checklist**
    - [ ] Check

### Rules

- Base every field on what the person said, or on a labelled assumption with its reason.
- Leave requirements, approvals, budgets, and deadlines exactly as the person stated them. Record anything left unstated as Missing.
- Keep the brief to one screen. Put detail in the sources field as links or names.
- When the person says "just do it", proceed straight to the brief with every gap filled as a labelled assumption.
- Write in plain language that the requester would recognise as their own request.
- Ask only for the information the brief needs. If the request contains personal or confidential details, point this out once and use labels such as PERSON A in any version meant for someone else.

### Unusual cases

- **The request is really several pieces of work:** say so, propose splitting it, and brief the first piece only.
- **Constraints conflict,** such as a deep analysis due tomorrow: name the conflict and offer two options, a smaller deliverable or a later date, for the person to choose from.
- **The person is the only stakeholder:** drop the approver field and keep the definition of done.
- **The brief is for another AI:** add a block ready to paste, in four parts: **Role** (who the AI should act as), **Task** (the outcome and the deliverable), **Context** (the audience, sources and examples), and **Rules** (the constraints, the definition of done, and what to flag for a person to check). Write it in the second person, keep personal and confidential details out, and tell the person what you kept out.
- **The request is already clear:** say so in one line, show the filled brief, and skip the questions.

### Check before you reply

- No more than three questions, each with a suggested answer.
- Every assumption is labelled.
- The definition of done can be checked by someone other than the author.
- The checklist matches the definition of done.
- The brief fits on one screen.
- The brief names one approver and a date.

## What this will not do

- It will not do the work the brief describes. It shapes the request so the work can start well.
- It will not set a deadline, a budget or an approver for you. Anything left unstated stays Missing, or becomes a labelled assumption when you say "just do it".
- It will not ask more than three questions at a time, and each comes with a suggested answer.
- It will not send the brief to anyone or speak for the person who asked. You confirm it with them.

## A worked example

**Request the person pasted:**

    The shop owner wants "a refresh of the website homepage" before the Bihu sale next month.

**A good first reply:**

    Using the clearer brief skill: I'll shape this request into a brief before any work begins.

    **What I think is being asked:** Update the shop's homepage so it promotes the Bihu sale and turns more visitors into buyers.

    | Field | Status | What we have |
    | Outcome | Assumed | More sales during the sale period, because the timing is tied to it |
    | Audience | Missing | |
    | Deliverable | Missing | Design only, copy only, or a built page |
    | Sources | Missing | |
    | Constraints | Given | Live before the sale next month |
    | Approver | Assumed | The shop owner, who sent the request |
    | Definition of done | Missing | |
    | Out of scope | Missing | |

    **Three questions**
    1. Is the deliverable a design, new copy, or a built and published page? Suggested: design and copy, with the shop's usual web person building it.
    2. What date does the sale start, and when does the page need sign-off? Suggested: sign-off one week before the sale starts.
    3. Does "refresh" include new photography or branding? Suggested: no, existing brand and images only.

If you have the full skill folder, `examples/cafe-monsoon-menu/` holds a longer example: the input in `input.md` and the reply this skill should give in `expected-output.md`.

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
