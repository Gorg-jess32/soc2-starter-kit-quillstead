# Kickoff Walkthrough Script (5 minutes)

Talking points for the recorded kickoff, delivered as if Dana (CEO) and Marcus (CTO) were on the call. About 700 words, which runs close to 5 minutes at a relaxed pace. Speak from the bullets; don't read them word for word.

> Fictional client. Portfolio exercise.

**Recording tips**
- Share the deck full screen; keep your camera on in a corner.
- Pause for a beat after each "question for you" as if waiting for an answer, then keep going.
- Aim for slide timings in brackets. If you run long, trim slide 3.

---

### Slide 1: Title [0:00 to 0:20]
- "Hi Dana, hi Marcus. Thanks for making time. I'm Jessica, and I'll be leading your SOC 2 engagement."
- "Today's goal is simple: agree on scope, walk through the next 30 days, and leave with clear owners."

### Slide 2: Why we're here [0:20 to 0:50]
- "You've got about 410 thousand in ARR across three deals sitting at security review, and you lost one last quarter for the same reason."
- "Prospects aren't being picky. You hold Social Security numbers and bank details for about 22,000 people."
- "So we want two things: a report that unblocks sales, and a program that would actually hold up if something went wrong."

### Slide 3: Agenda [0:50 to 1:00]
- "Five parts. The one that matters most is the last: three decisions I need from you this week."

### Slide 4: Scope [1:00 to 1:40]
- "The system is People Cloud and everything that runs it: AWS, GitHub and your deploy pipeline, Google Workspace, your laptops, and the monitoring and support tools."
- "AWS and your bank partner are carved out. We'll rely on their own SOC reports instead of auditing them."
- "Marketing site and CRM are out; no employee data lives there."
- **Question for you:** "Marcus, can Leo confirm staging has no production data? If it does, staging comes into scope."

### Slide 5: Criteria and report type [1:40 to 2:40]
- "Security is required. I'd add Availability, because payroll can't miss a pay date and your contracts already promise 99.9 percent uptime."
- "And Confidentiality, because salary data and tax forms are the core of what you hold."
- "I'd hold Processing Integrity until year two. It fits payroll, but it needs a QA process you'd be inventing under deadline pressure."
- "Privacy criteria are written for the company that owns the relationship with the employee. That's your customers, not you."
- "On report type: Type 1 first, around day 75, so sales has something to share this quarter. Then a six-month Type 2 window."
- **Question for you:** "Dana, could you email the three prospects to confirm a Type 1 unblocks them? That's the one assumption this plan rests on."

### Slide 6: What we found [2:40 to 3:20]
- "Good news: a lot of the hard technical work is done. SSO, MFA, PR approvals, encryption, backups, alerting. It just isn't written down."
- "The gaps are mostly process. The urgent one: two former contractors still have GitHub access. That's the first thing an auditor would find, and Leo can fix it today."
- "The other big one is that backups have never been restored as a test. Since Availability is in scope, we'll do that in week three."

### Slide 7: 30-day plan [3:20 to 3:55]
- "Scope signed by day 5, risk assessment by day 10."
- "Day 15 is our first milestone review. You'll see all ten policies in draft and a ranked gap list."
- "Policies approved by day 20, and day 30 is the readiness review, where we pick an auditor."
- "Every task has an owner and a date in the tracker. I'll send it right after this call."

### Slide 8: Roles [3:55 to 4:20]
- "Each control has one named owner. Marcus, you're carrying the most as interim security lead, about four hours a week."
- **Question for you:** "Is that realistic? If not, tell me now; it's the biggest risk to our day 30 date."
- "We'll do a 30-minute weekly check-in and keep everything else async."

### Slide 9: Starting point [4:20 to 4:40]
- "We have 63 controls covering all 38 criteria in scope. Nine already work, 18 are partway there."
- "Most of what's left is documents and routines, not engineering projects."

### Slide 10: This week [4:40 to 5:00]
- "Three decisions by day 5: the boundary, the three criteria, and Type 1 first."
- "Four quick actions this week, listed here."
- "I'll send the scoping memo, tracker, and notes within the hour. Thanks, both of you."
