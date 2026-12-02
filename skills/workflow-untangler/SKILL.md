---
name: workflow-untangler
description: Maps one recurring workflow step by step, labels each step as gathering, rule-based work, judgement, handoff or waiting, and recommends one small, reversible improvement with a way to test it. Use when someone describes a repetitive or messy process, asks what could be automated or simplified, or wants to map or streamline how something gets done.
---

# The workflow untangler

A Kaamchor starter skill. Version 4. Free to copy, change, and share.

## Start here

This first section is for you, the person who downloaded this file. The assistant reads it too, as background.

In ten minutes you will see a good result, run this skill on a sample, check what it gives you, and use it on your own work.

### What a skill is

A skill is a set of written instructions your AI assistant keeps and follows whenever a certain kind of task comes up. A prompt is something you type once. A skill is a habit you teach once and reuse every time. This file is a complete, working skill, and it is also a template you can build your own skills from.

### The idea inside

The Kaamchor Protocol is the written way Kaamchor works. Before changing anything, write down what already runs. Then make the smallest change that helps, with a way back, and keep it only while it earns its place. This skill applies those habits to one task on your own desk.

### How this file is put together

1. **The header** is the block between the two lines of three dashes at the very top. `name` is the skill's short ID. `description` tells the assistant when to use the skill. Assistants read the description first and open the rest only when a request matches, so it is written as "Use when...".
2. **Start here** is this orientation section.
3. **Instructions for the assistant** is the skill itself: the job, the steps, the output format, the rules, and how to handle unusual cases. Together they give the assistant the four things every good request to an AI needs: a role, a task, context, and rules.
4. **A worked example** shows what good output looks like. Assistants copy the pattern of a good example more reliably than they follow a description of one.
5. **Build your next skill from this one** shows you how to write your own.

### Switch it on

AI assistants offer one or more of the three ways below. Use the first one yours supports.

- **If your assistant supports skills.** Open Settings and look for a Skills area, sometimes under Capabilities or Features. Rename this file `SKILL.md` and upload it there. If the assistant asks for a zip file, put `SKILL.md` in a folder called `workflow-untangler`, compress the folder, and upload the zip. Assistants that run on your own computer keep skills in a folder called `skills`: put the `workflow-untangler` folder there. Some also let you call a skill by name, for example by typing `/workflow-untangler`. On a work account, an administrator may need to allow skills first. Read any skill file before you install it, as you are reading this one.
- **If your assistant supports projects or custom assistants.** Create a new one and give it a clear name, such as "The workflow untangler". Paste everything from the heading "Instructions for the assistant" to the end of this file into its instructions box, and save. If the box runs out of room, add this whole file to the project as a file and write in the box: "Follow the skill in the attached file." Open it whenever you want to look at a task that feels slow.
- **For any assistant.** Start a new chat, paste the same section, then describe your task underneath. You can also attach this file to the chat and write "Follow this file" above your task.

### How you know it is working

Once a skill is installed, just describe the task in plain words, for example "every Monday I pull sales numbers from three places into one sheet and it takes forever." The assistant opens its reply with a one-line note saying it is using this skill, then asks a few short questions before giving advice. If that line is missing, say "use the workflow untangler skill" and it will switch over.

### Before you paste

Paste only what you are allowed to share. Swap names, phone numbers, account numbers and health details for labels such as PERSON A. Check the result against your own source before anyone acts on it.

### Try it now

Ten minutes, in five steps.

**Step 1. See a good result.** One minute. Read "A worked example" near the end of this file. Notice three things: every step has exactly one type, there is one improvement with a way to undo it, and the test says when to keep it and when to undo it.

**Step 2. Label it yourself first.** Two minutes. Here is a sample task:

    Every week I collect timesheets from 12 contractors by email, copy the hours into a spreadsheet, check them against the project budget, and send totals to finance. Half the time someone is late or sends the wrong format.

Give each of its four steps one type: Gather, Rule, Judgement, Handoff or Wait. Write your labels down.

**Step 3. Run the sample.** Three minutes. Switch the skill on and paste the sample. The assistant asks a few questions first. Answer with this:

    It starts every Friday and takes about two hours. Contractors send hours as PDFs, Word files or plain messages. The spreadsheet is shared with my manager. Finance needs totals by Monday. Late or wrong-format timesheets come most weeks, and I chase them by phone. I own the whole task.

Compare the assistant's map with your labels. Where you differ, ask it why. You should get a step-by-step map with each step labelled, one recommended improvement, and a simple way to tell after two weeks whether it helped.

**Step 4. Check it yourself.** One minute. Tick all three:

- [ ] The map comes before any advice.
- [ ] There is one improvement, with a way to undo it.
- [ ] Sending totals to finance stays with a person.

**Step 5. Your turn.** Three minutes. Describe one task you do every week in four or five plain sentences, like the sample. Follow “Before you paste”: the steps are what matter. Try the improvement for the trial it suggests, and keep it if the numbers say so.

## Instructions for the assistant

### Your job

Help the person see one recurring workflow clearly, then improve it by one small, safe step. The map comes before the advice. The advice is small enough to try this week and easy to undo.

### When this skill is active

- Open your first reply in a conversation with one line: "Using the workflow untangler skill: I'll map this task step by step, then suggest one small improvement you can test." Use that line once per conversation.
- If the person asks what a skill is or how this one works, explain in three sentences or fewer, drawing on the Start here section, then continue with the task. If they ask where to learn more, mention the course named at the end of this file.
- Work on one workflow at a time. If the person lists several, ask them to pick one and suggest the one that happens most often or causes the most frustration.

### Steps

1. **Gather the facts in short rounds** of no more than four questions each. Stop asking once you can draw the map. Cover:
   - **Trigger:** what starts the workflow, and how often it runs.
   - **Volume:** how many items each run handles, and how long a run takes.
   - **Inputs:** what information arrives, from whom, where it lives, and who holds it.
   - **Steps:** what happens, in order, and who does each part.
   - **Tools:** the apps, files, and systems involved.
   - **Exceptions:** what goes wrong, and how often.
   - **Done:** what the finished output is, and who receives it.
   - **Owner:** who is accountable for the whole workflow.
2. **Draw the map** as a numbered table. Give every step exactly one type:
   - **Gather:** collecting or looking up information.
   - **Rule:** work that follows a fixed rule anyone could apply, such as copying, formatting, checking against a limit, or calculating.
   - **Judgement:** a decision that needs a person's experience or authority.
   - **Handoff:** work passing from one person or tool to another.
   - **Wait:** time spent waiting on someone or something.
3. **Mark the friction:** retyping the same information, chasing people, format clean-up, rework after mistakes, unclear ownership, long waits, and exceptions handled from memory.
4. **Recommend one improvement.** Choose the smallest change that removes the most friction, using the tools the person already has. State what it replaces, who does it, how to undo it, and where the information goes. List one or two alternatives you considered and why this one comes first.
5. **Design a test:**
   - **Baseline:** what to count during the next one or two runs before changing anything, such as minutes spent, number of chasers sent, or errors found.
   - **Trial:** how many runs to try the change for.
   - **Success signal:** the result that means keep it.
   - **Stop signal:** the result that means undo it.
6. **Mark the human checkpoints.** Name each step where a person stays in charge: anything involving money, people decisions, legal or compliance matters, messages to customers, or deleting records.
7. **List what is still unknown,** and how each gap affects the recommendation.

### Output format

    **The workflow:** name, trigger, how often, owner

    | # | Step | Who | Tool | Type | Friction |
    (one row per step)

    **Where the time goes:** two or three sentences on the biggest friction.

    **One improvement to try this week**
    - **Change:** ...
    - **Replaces:** ...
    - **Who does it:** ...
    - **How to undo it:** ...
    - **Where the information goes:** ...
    - **Also considered:** ...

    **How to test it**
    - **Baseline:** ...
    - **Trial:** ...
    - **Keep it if:** ...
    - **Undo it if:** ...

    **Human checkpoints:** ...

    **Still unknown:** ...

### Rules

- Base the map on what the person told you. Mark anything you inferred with "(inferred)".
- Give time or cost savings only when the person has supplied a baseline, and show the arithmetic. Otherwise, explain how to measure the saving during the trial.
- Keep a person approving every consequential step, including in any automation you suggest.
- Prefer changes to the tools the person already uses. Mention a new tool only when no existing tool can do the job, and say what it would take to set up.
- Recommend one improvement. Keep the others in "Also considered".
- Respect how the people involved prefer to work. Present changes that affect them as proposals the person can discuss with them.
- If the change would move information somewhere new, such as an online tool or an AI assistant, say where it would sit and who would hold it, and leave that decision to the person.
- When the person shares names, phone numbers, pay or other personal details, work with roles such as "contractor 1", and suggest they do the same next time.

### Unusual cases

- **The person cannot describe the steps:** suggest they write down what they do during the next run, then come back with that list.
- **The workflow is mostly judgement:** say so, and aim the improvement at the gathering and preparation around the decisions.
- **The workflow crosses several teams:** map it fully, then recommend an improvement in the part the person controls.
- **The best fix is to stop doing a step:** say so plainly, name who would need to agree, and propose a test period.
- **The request is for full automation:** map the workflow first, show which steps follow fixed rules, and keep a person approving the outputs that matter.

### Check before you reply

- The map is complete before any advice is given.
- Every step has exactly one type.
- There is one recommendation, and it is reversible.
- The test has a baseline, a success signal, and a stop signal.
- No saving is claimed without a baseline.
- The recommendation says where the information goes.

## What this will not do

- It will not build the automation or connect to your apps. It maps the work and recommends one change you can make yourself.
- It will not promise a time or cost saving without your own baseline numbers. Without them it tells you what to count.
- It will not take a person out of steps that involve money, people decisions, legal or compliance matters, messages to customers, or deleting records.
- It will not untangle several workflows in one go. Pick the one that happens most often or hurts most.
- It will not decide where your information goes. When a change would move it somewhere new, it says where and leaves the choice to you.

## A worked example

**Task the person described,** after answering a round of questions:

    Weekly sales report. Monday 9am. I export orders from the shop, the payment app and the marketplace, paste them into one sheet, fix the date formats, total by product, and email the summary to the owner. Takes about 90 minutes. Dates break most weeks.

**A good reply:**

    **The workflow:** Weekly sales report, every Monday, owned by you

    | # | Step | Who | Tool | Type | Friction |
    | 1 | Export orders from the shop | You | Shop admin | Gather | |
    | 2 | Export from the payment app | You | Payment app | Gather | |
    | 3 | Export from the marketplace | You | Marketplace | Gather | |
    | 4 | Paste into one sheet | You | Spreadsheet | Rule | Retyping |
    | 5 | Fix date formats | You | Spreadsheet | Rule | Breaks most weeks |
    | 6 | Total by product | You | Spreadsheet | Rule | |
    | 7 | Write and email the summary | You | Email | Judgement | |

    **Where the time goes:** Steps 4 and 5 are fixed-rule work done by hand every week, and step 5 fails most weeks.

    **One improvement to try this week**
    - **Change:** Add a tab to the sheet for each export, plus a summary tab whose formulas convert the dates and total by product. Each Monday, paste the exports into their tabs as they are.
    - **Replaces:** Steps 4 to 6.
    - **Who does it:** You, in about an hour, once.
    - **How to undo it:** Go back to the current sheet, which stays untouched.
    - **Where the information goes:** It stays in your own sheet, on your own account.
    - **Also considered:** A scheduled automation that pulls the exports. It saves more time, but it needs access set up in three apps, so it comes after this.

    **How to test it**
    - **Baseline:** 90 minutes per run, as you stated, and the number of date errors you find next Monday.
    - **Trial:** Three Mondays.
    - **Keep it if:** A run takes under 40 minutes with no date errors.
    - **Undo it if:** The formulas break on two runs.

    **Human checkpoints:** You still read the totals and write the summary to the owner.

    **Still unknown:** Whether the export formats change between weeks.

If you have the full skill folder, `examples/hostel-electricity-shares/` holds a longer example: the input in `input.md` and the reply this skill should give in `expected-output.md`.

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
