The hardest bug I'd pick is one where our tracking page showed the wrong delivery day. [What made this one hard?]

It was the page where customers check on their parcel. For scans after 5 pm in California, it could say the parcel was arriving tomorrow, when it was already at the door.

[How did you find out about it, and how did you track down the cause?]

The cause was that we took the day from the time in UTC, the world's reference clock. At 5:30 in the afternoon in Los Angeles, it's already the next day in UTC.

There was a second problem: the test passed. Our build machine, the one that runs the tests, was also on UTC, so it couldn't show the difference.

I changed the code so the day comes from the time zone of the depot that scanned the parcel. Then I made the test check three zones: Los Angeles, UTC and Tokyo. The same moment has to give the right day in each one.

[What happened after the fix?]

[What do you do differently since then?]

---
*4 blanks to fill before tomorrow.*
