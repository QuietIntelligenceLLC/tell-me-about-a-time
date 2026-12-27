The hardest bug I fixed was a date that was wrong only in the evening, and only for some customers.

I worked on a parcel tracking app. Its page tells people which day their parcel was delivered. Parcels scanned after 5 pm in California showed the wrong day. The page said the parcel would arrive tomorrow, but it was already at the door. [How did you find out about it, and how did you track it down?]

The cause was that our code took the day from the UTC time. A scan at 17:30 in Los Angeles is already tomorrow in UTC. So the date was wrong for every evening scan on the US west coast.

It was hard to catch because our test passed. The build machine runs in UTC too, so the test never saw the problem.

I changed the code to take the day from the time zone of the depot where the parcel was scanned. Then I rewrote the test to run in three time zones: Los Angeles, UTC and Tokyo. Now the test fails if the code uses the wrong zone. [What happened after the fix? Did the complaints stop?]

[What do you do differently since then?]

3 blanks to fill in. Nothing else in the story is invented.
