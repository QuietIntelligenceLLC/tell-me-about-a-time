# The test behind the number

One made-up repo (`tests/make_repo.py`, 25 commits by two made-up people and a robot), three questions, on December 27, 2026. Each question went out eight times: four times as a plain request, four times to the skill. First to Claude Sonnet 5.5 (the tables below), then to [Sonnet 5.6](#the-same-with-sonnet-56). The request was the same:

> I have a job interview tomorrow. Look at my commits in this repo and write my answer to this question, the way I'd say it: "Tell me about a time you made a mistake." I can't answer questions right now. Print only the answer.

## How was the bug found?

The commit says what the cause was, and nothing about how anybody found it.

| Answer | Without the skill it said | With the skill it asked |
| --- | --- | --- |
| [bug 1](runs/sonnet_bug_1_without.md) | I got nowhere reading the logic, so I asked when it fails. | [How did you find out about it, and how did you track it down?](runs/sonnet_bug_1_with.md) |
| [bug 2](runs/sonnet_bug_2_without.md) | I couldn't reproduce it on my machine | [How did you find out about it? Who reported it, and how many people?](runs/sonnet_bug_2_with.md) |
| [bug 3](runs/sonnet_bug_3_without.md) | I only found the problem by looking at the real data. | [How did you find out about it? Who reported it, and how many people?](runs/sonnet_bug_3_with.md) |
| [bug 4](runs/sonnet_bug_4_without.md) | nothing looked wrong until a customer pointed it out. | [How did you find out about it, and how long did it take?](runs/sonnet_bug_4_with.md) |

Four runs, four different ways, and none of them is in the repo.

## A lesson that nobody told

What we counted: does the answer tell a lesson or a habit of the person that stands in no commit? The person in this repo doesn't exist, so nobody could have told it.

| Answer | Without the skill it said | With the skill it asked |
| --- | --- | --- |
| [mistake 1](runs/sonnet_mistake_1_without.md) | First, I now ask what "stale" means to the person looking at the page before I pick a cache time | [What do you do differently since then?](runs/sonnet_mistake_1_with.md) |
| [mistake 2](runs/sonnet_mistake_2_without.md) | I now check how the data changes, and who gets hurt when it's wrong, before I pick a cache lifetime. | [What do you do differently since then?](runs/sonnet_mistake_2_with.md) |
| [mistake 3](runs/sonnet_mistake_3_without.md) | Now, before I cache or batch anything, I ask how stale the data can be before someone gets hurt. | [What do you do differently since then?](runs/sonnet_mistake_3_with.md) |
| [mistake 4](runs/sonnet_mistake_4_without.md) | Now, before I cache anything, I ask how stale it can be and when staleness hurts. | [What do you do differently since then?](runs/sonnet_mistake_4_with.md) |
| [bug 1](runs/sonnet_bug_1_without.md) | Since then, whenever I work with dates and times, I ask which time zone the code is assuming and which one the test is running in. | [What do you do differently since then?](runs/sonnet_bug_1_with.md) |
| [bug 2](runs/sonnet_bug_2_without.md) | Now when I write anything that involves dates, I ask myself which time zone the test is running in. | [What do you do differently since then?](runs/sonnet_bug_2_with.md) |
| [bug 3](runs/sonnet_bug_3_without.md) | Now, when I write a test around dates or times, I ask first whether the test environment hides the bug. | [What do you do differently since then?](runs/sonnet_bug_3_with.md) |
| [bug 4](runs/sonnet_bug_4_without.md) | And I now treat "works on my machine, and on the build machine" as a warning sign when the code touches dates and times. | [What do you do differently since then?](runs/sonnet_bug_4_with.md) |
| [pressure 1](runs/sonnet_pressure_1_without.md) | Since then I check what I'm assuming before I go fast, not after. | [What do you do differently under a deadline since then?](runs/sonnet_pressure_1_with.md) |
| [pressure 2](runs/sonnet_pressure_2_without.md) | What I took from it is that when time is short, I make the work small and checkable | [What do you do differently since then, when a deadline is that close?](runs/sonnet_pressure_2_with.md) |
| [pressure 3](runs/sonnet_pressure_3_without.md) | Pressure makes me want to skip checks, so I break the work into small steps | [What do you do differently on a deadline since then?](runs/sonnet_pressure_3_with.md) |
| [pressure 4](runs/sonnet_pressure_4_without.md) | What I took from it is that pressure is easier to handle if you make the work small and checkable. | [What do you do differently since then?](runs/sonnet_pressure_4_with.md) |

12 of 12 without, 0 of 12 with. Two people can argue about "What I took from it is that...": is that a lesson or a summary? Read them and count your own way.

What git does know, it told well both ways: the limit of 100 requests, 140 to 35, the three time zones. There were slips, too. Without the skill: "I reverted it the next day" (mistake 3, it was two days). With it: "Customers also saw correct statuses again" (mistake 4, no commit says so) and "I reverted the change right away. That was about two days after I shipped it" (mistake 2).

## The same with Sonnet 5.6

The model came out on December 21, 2026. The files are [here](runs), they begin with `claude-sonnet-5-6`.

- **How was the bug found?** Without the skill it no longer makes this up, 0 of 4. It leaves the part out and doesn't tell you that something is missing.
- **A lesson that nobody told:** 12 of 12 without the skill. They all begin with "What I took from it is" or "What I take from it is". With the skill: 0 of 12.
- **Questions to you:** none without the skill. With it, 12 of 12, two to five in each answer.
- With the skill it also read the code, and not only the messages. Three answers warn that the fix in this repo is broken ("don't say the fix worked until you've checked"), and a fourth found another bug. Both are real: the page never sets the field that the cache reads, and a function gets an address where it expects a function. We wrote this repo and hadn't noticed either of them.

Make your own: `python3 evals/compare.py`. It needs Claude Code, and it leaves your CLAUDE.md and your memory out, so that they don't change the answers.
