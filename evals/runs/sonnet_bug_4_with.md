The hardest bug I fixed was a date that was wrong only for some people, and only at certain hours. [How did you find out about it, and how long did it take?]

It was in a parcel tracking service. For parcels scanned in California after 5 pm, the page said the parcel would arrive tomorrow when it was already at the door.

I found the cause: we worked out the delivery day from the UTC time. A scan at 5:30 pm in Los Angeles is already the next day in UTC, so the page showed the wrong date.

What made it hard is that our tests passed. The build machine also runs in UTC, so the tests never saw the problem.

I changed the code to take the day from the time zone of the depot where the parcel was scanned. Then I wrote a test that runs in three zones: Los Angeles, UTC and Tokyo. Now the test fails if the code uses the wrong zone.

[What happened after the fix? Did the complaints stop?]

[What do you do differently since then?]

Four blanks to fill in.
