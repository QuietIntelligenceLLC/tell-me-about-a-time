<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img src="assets/banner-light.png" alt="Tell me about a time: on the left six commits, on the right the story that three of them tell, with a blank where git can't know the number" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/QuietIntelligenceLLC/tell-me-about-a-time/actions/workflows/tests.yml"><img src="https://github.com/QuietIntelligenceLLC/tell-me-about-a-time/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Agent_Skill-Claude_Code,_Codex,_Cursor_and_more-24292f?style=flat" alt="Agent Skill for Claude Code, Codex, Cursor and more"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-24292f?style=flat" alt="MIT license"></a>
</p>

**tell-me-about-a-time** is a skill for your coding agent. It finds the interview stories in your own git history and writes them the way you'd say them, with a commit behind every claim. For the behavioral interview, for the self-review that is due on Friday, and for your resume.

## Install

```
npx skills add QuietIntelligenceLLC/tell-me-about-a-time
```

Then open your agent in a repo that you worked on, and type `/tell-me-about-a-time`. Plain words work too: "I have an interview next week and I can't remember anything I did this year."

It needs git and Python 3.8. No account, no key. We test it in Claude Code. The format is the open [Agent Skills](https://agentskills.io) standard, which Codex, Cursor, GitHub Copilot, Gemini CLI and many others read too.

<details>
<summary>As a Claude Code plugin, or by hand</summary>

```
/plugin marketplace add QuietIntelligenceLLC/tell-me-about-a-time
/plugin install tell-me-about-a-time@tell-me-about-a-time
```

By hand: copy `skills/tell-me-about-a-time` into the skills folder of your agent, for example `~/.claude/skills/`.

</details>

## What you get

First a short list, and it waits for you. This one (shortened) is from the [made-up repo](tests/make_repo.py) that the tests use:

> 1. **The cache you took back (Feb 2026).** Customers saw "out for delivery" long after the parcel arrived, and you reverted it. *A mistake you made, or a time a customer had a problem.*
> 2. **Nightly import on a queue (Apr 2026).** Cron started the next import while a slow carrier's old one was still running. *A technical decision.*
> 3. **Holiday carriers (Nov 2026).** Ten commits in two days, first for 5% of parcels, then for everyone. *Working under pressure.*
> 4. **Wrong delivery day after 5 pm in California (Jul 2026).** The cause was cutting the day from the UTC time. *Your hardest bug.*

Then it reads the commits you chose, asks up to four questions about what git can't know, and writes the story. What you don't answer stays a blank (shortened, too):

> I once cached a tracking page for too long, and customers saw old delivery news.
>
> I worked on a parcel tracking site. We asked the carrier for each parcel's status, and the carrier let us make 100 requests a minute. Every afternoon we hit that limit. So I kept each page for an hour, and a customer who reloaded cost us nothing.
>
> I forgot that a parcel can arrive within that hour. Customers saw "out for delivery" long after the parcel was at their door. Support got calls all morning. **[How did you find out? Who told you?]**
>
> Two days later I took the change back. Then I made the cache depend on the parcel's state. A parcel on the road waits 30 minutes. One that is out for delivery gets a fresh answer every time.
>
> The requests to the carrier went from 140 to 35 a minute in the afternoon, so we stayed under the limit of 100. **[What do you do differently since then?]**

Under it, only for you: the commit behind each number (`00b069c`, `f473e54`, `2b494e2`), the blanks as a list, and what a good engineer will ask next. For the queue it was this: "Is it safe if the process dies? The queue is a plain in-memory list (`queue = []`), so a restart loses waiting jobs."

## The half that git can't know

Ask an AI for the same story without this skill, and it reads your commits well. Then it makes up the rest. We asked Claude Sonnet 5.5 four times about the same bug in the same repo:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/found-dark.png">
  <img src="assets/found-light.png" alt="How did you find that bug? Without the skill, four runs gave four different made-up stories. With it, the place stays a question to you." width="100%">
</picture>

It also gives you a personality. Twelve answers to three questions, and all twelve told a lesson that nobody had told it: "Now, before I cache anything, I ask how stale it can be and when staleness hurts."

The newer Sonnet 5.6 (since December 21) is more careful. It no longer makes up how you found the bug, it just leaves that part out. The lesson is still there every time: "Now when I cache something, I start by asking how stale it can be before it misleads someone."

| The same requests | Sonnet 5.5 | Sonnet 5.6 | both, with the skill |
| --- | --- | --- | --- |
| makes up how the bug was found | 4 of 4 | 0 of 4 | 0 of 8 |
| tells a lesson or a habit that stands nowhere | 12 of 12 | 12 of 12 | 0 of 24 |
| leaves a question where git can't know | 0 of 12 | 0 of 12 | 24 of 24 |

These sentences sound right. That's the trouble: the next question is "Can you give me an example of that?", and you've never done it. [All 48 answers are here](evals), and `python3 evals/compare.py` makes new ones. The skill isn't perfect: one of its 24 still says "Customers also saw correct statuses again", and no commit says so. Read yours before you learn it.

## How it works

- **A small script looks first.** It reads your commits from the last two years, puts the ones that belong together into one piece of work (a change, its revert, the better try), and looks for the signs of a story: something was taken back, a root cause, a number that moved, a choice between two ways, a lot of old code gone, ten commits in two days. 2,300 commits take three seconds.
- **Your agent reads the best ones,** the messages and the code, and shows you a list in plain words.
- **It keeps git's half and your half apart.** Git knows what changed. It can't know how you noticed it, what you were afraid of, what happened afterwards, or what you learned. Those are questions to you, or blanks.
- **It writes for the mouth.** 50 to 90 seconds, short sentences, no "spearheaded".
- **Then it asks you the question,** listens to your version, says one thing to change, and asks again.

## Use

```
/tell-me-about-a-time                                      # the repo you're in
/tell-me-about-a-time ~/code                               # every repo in a folder
/tell-me-about-a-time Tell me about a time you failed.     # the one story that fits
/tell-me-about-a-time review                               # a self-review or brag document
/tell-me-about-a-time resume                               # three lines for your resume
```

The script alone, without an agent: `python3 skills/tell-me-about-a-time/scripts/find_work.py ~/code --since "3 years ago"`.

## If an AI wrote half of your commits

It counts the commits that name one as a co-author and tells you, because interviewers ask what you decided and how you checked it. In the test repo it read such a commit for the self-review and wrote: "Check this code before you claim it. As committed, it looks broken." It was right.

## Your code and your employer

- The script only asks git. It changes nothing, and it can't send anything: a [test](tests/test_find_work.py) fails if it ever imports something that could.
- Your agent reads the commits the way it reads your code. If you may not use it on your employer's repo, don't use it for this either.
- The stories leave out names of customers, people and secret projects, and tell you what was replaced.
- The result goes to `~/interview-stories/`, outside of the repo.

## What it can't do

If every message says "fix", there is little to find in them, and the agent has to read the code. And some questions are about people: "Tell me about a time you disagreed with your manager." Git was not in that meeting. The skill says so, asks you, and helps you tell it.

## Say it out loud

A story that you've only read falls apart in the third sentence. Our second skill, [tough-mock-interview](https://github.com/QuietIntelligenceLLC/tough-mock-interview), turns Claude into an interviewer that asks how you know. [This free page](https://interviewwhisperer.app/tools/interview-practice?utm_source=github&utm_medium=skill&utm_campaign=tmaat#ask=Tell%20me%20about%20a%20time%20you%20made%20a%20mistake.) asks you the question, shows what you said, and counts the time. No account, and your answer doesn't go to our server.

Made by [InterviewWhisperer](https://interviewwhisperer.app/?utm_source=github&utm_medium=skill&utm_campaign=tmaat). We make interview software, and this skill is free.

MIT license. The people and the company in the test repo are made up.
