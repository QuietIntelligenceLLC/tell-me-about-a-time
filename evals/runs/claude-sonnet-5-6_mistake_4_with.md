I once cached our tracking page for too long, and customers saw out-of-date delivery status.

This was on the page where customers check where their parcel is. It asks the carrier, the delivery company, for the latest news. The carrier allows 100 requests a minute, and we hit that limit every afternoon. So I kept a copy of each page for an hour, so that a reload cost nothing.

What I forgot is that a parcel can arrive within that hour. Customers saw "out for delivery" long after it was at the door, and support got calls all morning. [How did you hear about it, and how did you connect it to your change?]

I reverted the change. Then I brought caching back with a different rule: how long we keep a page depends on where the parcel is. On the road, 30 minutes. Out for delivery, we ask fresh every time. Delivered, a day. I also added tests for the on-the-road and out-for-delivery cases.

[How did it turn out after that second change?]

[What do you do differently since then?]

---

**3 blanks to fill.**

**Check this before the interview:** the second fix has a bug that is still in the code. `app/cache.py` reads `page["state"]`, but `render` in `app/tracking.py` never sets it, so viewing the same parcel a second time raises `KeyError: 'state'`. I reproduced that. The tests miss it because they build their own pages with a `state` in them.

So don't say the fix worked, and don't quote the commit's "140 to 35 requests a minute" unless you measured it on a version that ran. If asked, you could say: "Looking back, my tests used hand-made data and not the real page, so they missed a missing field."
