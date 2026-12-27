The hardest bug I fixed was a date that was wrong only for some people, at some hours. Our tracking page told customers their parcel would arrive tomorrow when it was already at their door.

I worked on a parcel tracking service. Each time a carrier scanned a parcel, we showed a delivery day. [How did you find out about it? Who reported it, and how many people?]

[How did you find the cause?] The cause was that we took the day from the UTC time, not from the time at the depot. A scan at 5:30 pm in Los Angeles is already the next day in UTC. So the page showed the wrong day for every scan after 5 pm in California.

The test had passed the whole time. The build machine also runs in UTC, so it could never see the problem. That was the part that made it hard.

I made two changes. First, the day now comes from the time zone of the depot. Second, I rewrote the test to run in three zones: Los Angeles, UTC and Tokyo. Now it fails if the zone is ignored.

[How did it end? Did the complaints stop? Did you check the older data?]

[What do you do differently since then?]

*Four blanks to fill in.*
