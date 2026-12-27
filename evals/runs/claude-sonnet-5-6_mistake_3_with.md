**"Tell me about a time you made a mistake."**

"I once cached a page for too long, and customers saw out-of-date delivery statuses.

It was the tracking page for parcels, the page a customer checks to see where their package is. The carrier only allowed 100 requests a minute, and we were hitting that limit every afternoon. So I saved a copy of each page for an hour, so that reloading it didn't cost us another request.

What I forgot was that a parcel can arrive within that hour. Customers saw "out for delivery" long after it was at the door, and support got calls all morning. [How did you hear about it, and how did you know it was your change?]

I reverted the change. Then I rebuilt it so that how long we keep a page depends on whether the parcel could have moved. One that's on the road can wait 30 minutes. One that's out for delivery gets a fresh answer every time. I also added tests for those two cases.

The aim was to get from 140 requests a minute down to 35, well under the limit. [Did you see that in production?]

[What do you do differently since then?]"

---

Fill the 3 blanks before you say it.

**Check this before the interview:** the current code looks broken. `cache.get` reads `page[1]["state"]` (`app/cache.py`), but `render` in `app/tracking.py` returns only `number` and `last`. A second view of the same parcel within the running process would raise a `KeyError`. The tests miss it because they put their own dictionaries, with `state`, into the cache. Unless something outside this code explains it, don't claim the fix worked. If they ask, say you found that the tests didn't cover the real page.
