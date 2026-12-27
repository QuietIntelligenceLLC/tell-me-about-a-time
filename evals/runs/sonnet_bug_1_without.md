The hardest bug I've fixed was a wrong delivery day on our parcel tracking page. Customers who had a parcel scanned in the evening in California saw that it would arrive tomorrow, when it was already at their door.

It was hard because nothing looked broken. The tests passed, and the code looked reasonable. It only went wrong for scans after 5 pm on the US West Coast, so it was easy to miss and hard to reproduce.

I got nowhere reading the logic, so I asked when it fails. It only failed in the evening, and only in some places. That pointed at time zones. A scan at 17:30 in Los Angeles is already the next day in UTC, and we were taking the delivery day from the UTC time.

The reason it had never been caught was in our own setup. The build machine runs in UTC, so the test ran in the one time zone where the bug can't show up. I think that was the most important finding, because a green test was giving us false confidence.

I made two fixes. The day now comes from the time zone of the depot where the scan happened, not from UTC. And the test now runs in three time zones, so the machine it runs on can't hide this kind of bug again.

The lesson I took from it is that a passing test only counts if it can fail in the situation you care about. Since then, whenever I work with dates and times, I ask which time zone the code is assuming and which one the test is running in.
