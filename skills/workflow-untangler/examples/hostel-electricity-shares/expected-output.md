# Expected output

A good reply after the person's answers. Wording can differ; one type per step, one reversible change, and a test with a stop signal should not.

```text
**The workflow:** Monthly electricity shares, last day of the month, owned by you

| # | Step | Who | Tool | Type | Friction |
| 1 | Residents send meter photos | Residents | WhatsApp | Gather | |
| 2 | Chase missing or blurry photos | You | WhatsApp | Wait | 5 or 6 rooms a month |
| 3 | Read each photo and type the reading | You | Spreadsheet | Rule | Retyping, misreads |
| 4 | Work out units and amount per room | You | Spreadsheet | Rule | |
| 5 | Warden checks the total | Warden | Spreadsheet | Judgement | |
| 6 | Message each resident their amount | You | WhatsApp | Handoff | 40 separate messages |
| 7 | Settle disputes by finding the photo again | You | WhatsApp | Rule | 3 or 4 a month, photo hard to find |

**Where the time goes:** Steps 3 and 7 are the same job done twice: you read a photo once to type it, and again when someone disputes it, because the photo and the number are kept in different places. Step 6 is 40 messages typed by hand.

**One improvement to try this week**
- **Change:** Add three columns to your sheet: the date of the photo, "photo saved as" (a file name such as room-12-june.jpg in one folder on your laptop), and a ready message built by a formula, for example "Room 12: 84 units, ₹756. Photo of your meter on 30 June attached." Copy each message into WhatsApp with its photo.
- **Replaces:** Typing 40 messages, and searching chats for photos during disputes.
- **Who does it:** You, about an hour once to set up the columns and the folder.
- **How to undo it:** Delete the three columns. Your current sheet is otherwise unchanged.
- **Where the information goes:** It stays where it is now: your sheet and a folder on your laptop.
- **Also considered:** A shared form where residents type their own reading. It would save typing, but it moves readings into a new online tool and residents may type wrong numbers, so it comes after this.

**How to test it**
- **Baseline:** Next month-end, before changing anything, note the hours spent and the number of disputes. You already estimate about 6 hours and 3 or 4 disputes.
- **Trial:** Two month-ends.
- **Keep it if:** Disputes are settled the same day and the whole job takes under 4 hours.
- **Undo it if:** Saving and naming the photos takes longer than the time it saves.

**Human checkpoints:** The warden still checks the total before anything is sent, and you still read each message before it goes, because it asks a resident for money.

**Still unknown:** Whether residents would accept the message with a photo as proof, and how the tariff per unit is set. If the tariff changes during a month, the formula needs a second rate.
```

What to check in this reply:

- The map comes before the advice, and each step has one type.
- No saving is promised beyond the person's own estimate of 6 hours.
- The change uses the sheet and WhatsApp the person already has.
- Asking residents for money stays with a person.
