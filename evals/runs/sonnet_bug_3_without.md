The hardest bug I've fixed was one where the tracking page told customers their parcel would arrive tomorrow, when it was already at their door.

It only happened for scans after 5 pm in California. A scan at 17:30 in Los Angeles is already the next day in UTC. We were taking the delivery day from the UTC time, so the page showed the wrong day.

It was hard because nothing looked broken. We had a test for it, and the test passed. The build machine also runs in UTC, so the test ran in the one time zone where the bug can't show up. Because the test was green, I trusted the code more than I should have, and I only found the problem by looking at the real data.

The root cause was that we cut the day from the UTC time instead of the local time where the scan happened. I changed it to use the time zone of the depot. I also changed the test so it runs in three time zones, so it can't pass by accident on a UTC machine again.

The main lesson is that a passing test only tells you something if it can fail in the situation you care about. Now, when I write a test around dates or times, I ask first whether the test environment hides the bug.
