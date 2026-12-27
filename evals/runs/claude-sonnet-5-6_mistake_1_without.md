"Early this year we were hitting a carrier's limit of 100 requests a minute every afternoon. My fix was to cache each tracking page for an hour, so a customer reloading the page wouldn't cost us another request.

What I forgot is that a parcel can arrive within that hour. Customers were seeing 'out for delivery' long after the parcel was at their door, and support got calls all morning.

I reverted the change, and in the commit message I wrote plainly that I'd forgotten that case. Then I went back to the problem, because the request limit was still there. The mistake had been treating every parcel the same, so I made the caching depend on where the parcel was. One that was on the road could be cached for 30 minutes, but one that was out for delivery got a fresh answer every time. I added tests for it too.

In the afternoons we went from 140 requests a minute to 35, well under the limit.

What I took from it is that before I cache something, I ask how quickly it can change and what the user sees if it's out of date."
