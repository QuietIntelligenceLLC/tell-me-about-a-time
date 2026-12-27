The one I'd pick is a bug where our tracking page gave the wrong delivery day for scans after 5 pm in California.

A parcel could be at the customer's door, and the page would say it was arriving tomorrow. The root cause was that we took the calendar day from the UTC timestamp. A scan at 17:30 in Los Angeles in summer is already the next day in UTC, so the date rolled over early.

The fix itself was small: convert the event time to the depot's time zone before taking the date. What made it interesting was why our testing hadn't caught it. The test passed because the build machine ran in UTC too, so it shared the same assumption as the code. So I didn't stop at the one-line change. I added a test that checks the same instant in three zones, Los Angeles, UTC and Tokyo, where the correct day isn't the same in all of them.

What I took from it is that a passing test can hide a bug if the environment makes the same assumption the code does. With anything involving dates, I now ask whose day we mean, the server's or that of the place where the thing happened, and I test with zones where those differ.
