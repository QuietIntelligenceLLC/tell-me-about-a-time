The one I'd pick is a bug where our tracking page showed the wrong delivery day, but only for scans after 5 pm in California.

A parcel would be scanned at 5:30 in the afternoon in Los Angeles, and the page would say it was arriving tomorrow when it was already at the door.

The root cause was that we were cutting the day from the UTC timestamp. At 5:30 pm in Los Angeles it's already the next day in UTC, so we took tomorrow's date.

What made it tricky was that we had a test, and it passed. The build machine ran in UTC too, so the test environment shared the same assumption as the code and couldn't show the problem.

I changed it so the day comes from the depot's time zone, and I made the test run in three time zones. The fix itself was small. What I took from it is that a passing test can depend on where it runs, so with anything involving dates, I ask which time zone the day belongs to and test more than one.
