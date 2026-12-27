"The one I'd pick is a bug where our tracking page said a parcel would arrive tomorrow, when it was already at the door.

This was on the page where customers check where their parcel is. [How did you find out about it, and who noticed first?]

[How did you track down the cause, and what made it hard?]

The root cause was that we took the delivery day from the time in UTC, the global reference clock. So a scan at 5:30 in the afternoon in Los Angeles already counted as the next day.

There was a test, but it passed, because the build machine runs in UTC too. So the one place that should have caught it had the same blind spot.

I changed the code so the day comes from the time zone of the depot, where the parcel was scanned. I also added a test that runs in three zones: Los Angeles, UTC and Tokyo. The same moment has to give the right local day in each one.

That conversion is still in the code. [What happened for customers after the fix?]

[What do you do differently since then?]"

*4 blanks to fill before tomorrow.*
