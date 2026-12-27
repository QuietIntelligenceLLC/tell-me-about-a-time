The one I'd pick is a bug in parcel tracking where we showed the wrong delivery day for scans after 5 pm in California.

A parcel would be scanned at 17:30 in Los Angeles, and our page would say it was arriving tomorrow, when it was already at the door. The root cause was that we took the calendar day from the UTC timestamp, and at 17:30 Pacific in summer, it's already the next day in UTC.

What made it tricky was that we had a passing test. The build machine also ran in UTC, so the test environment shared the same blind spot as the code, and a green build told us nothing about this case.

The fix itself was small: work out the day in the time zone of the depot. The more important part was the test. I changed it to check the same moment in three zones, Los Angeles, UTC and Tokyo, where the expected day isn't the same in all of them. That way it no longer passes just because of where it happens to run.

What I took from it is that a timestamp and a calendar day are different things. Before turning one into the other, I ask "whose day is this?" And when a test passes, I check whether it's only passing because of the environment it's in.
