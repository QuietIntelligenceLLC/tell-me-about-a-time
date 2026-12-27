"The one I'd pick is a bug where our tracking page showed the wrong delivery day, and the test still passed.

This was on the page where customers check where their parcel is. For scans after 5 pm in California, the page could say a parcel was arriving tomorrow when it was already at the door.

[How did you find out about it?]

[How did you track down the cause, and what made it hard?]

The root cause was that I took the day from the time in UTC, the global reference clock. At 5:30 in the afternoon in Los Angeles, it's already the next day in UTC. And the test didn't catch it, because our build machine runs in UTC too. So the test environment had the same blind spot as the code.

I changed it so the day comes from the time zone of the depot attached to the scan. It's a one-line fix. I also added a test for that in three time zones: Los Angeles, UTC and Tokyo.

[What happened after the fix shipped?]

[What do you do differently since then?]"

---
Fill the 4 bracketed blanks before your interview, since git doesn't record those parts (including why this was your hardest bug).
