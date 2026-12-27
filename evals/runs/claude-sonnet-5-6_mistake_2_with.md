I once cached a page for too long, and customers saw out-of-date delivery status.

It was on our parcel tracking page, the one customers check to see where their package is. We get that information from the carrier, who allows 100 requests a minute, and we were hitting that limit every afternoon. So I saved a copy of each page for an hour, so that reloading it didn't cost us another request.

What I forgot is that a parcel can arrive within that hour. Customers saw "out for delivery" long after it was at the door, and support got calls all morning. [How did you hear about it, and what did you check first?]

I reverted the change, so every visit got a fresh answer again. Then I brought caching back with a rule based on where the parcel was. On the road, the page could be 30 minutes old. Out for delivery, it was fetched fresh every time. I added tests for those two cases. The goal was to get from 140 requests a minute down to 35, safely under the limit.

[What do you do differently since then?]

---

**2 blanks to fill.**

**Check this before the interview:** the current code looks broken. `cache.get` reads `page[1]["state"]` (`app/cache.py`), but `render` in `app/tracking.py` never sets `state`, so a second visit to the same parcel would raise `KeyError`. The tests pass because they build their own pages with `state` in them. I haven't run it or changed anything, so don't say the fix worked until you've checked. If it is broken and they ask, say so plainly.
