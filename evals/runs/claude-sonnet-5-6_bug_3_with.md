The one I'd pick is a bug where our tracking page showed the wrong delivery day, and the test still passed.

This was a page where customers follow their parcels. For scans after 5 pm in California, it could say a parcel would arrive tomorrow when it was already at the door.

[How did you first hear about it or notice it?]

[How did you track down the cause? What did you check first?]

The root cause was that we took the date from the time in UTC, the universal reference time. At 5:30 in the afternoon in Los Angeles, it's already the next day in UTC. And the test didn't catch it, because the machine that built and tested our code ran on UTC too.

I changed it so the day comes from the time zone of the depot. Then I made the test check three depot zones: Los Angeles, UTC and Tokyo. The same moment has to give the right day in each one. That fix and that test are still in the code.

[What do you do differently since then?]

---
Fill the 3 blanks before tomorrow. The story comes from commit `5b7f019`, and I couldn't save a copy to `~/interview-stories/` because that needed your approval.
