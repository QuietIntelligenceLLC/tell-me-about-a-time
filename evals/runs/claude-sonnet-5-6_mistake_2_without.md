"In February 2026, I was working on a parcel tracking page. Our carrier allowed 100 requests a minute, and we were hitting that limit every afternoon. So I cached each tracking page for an hour, so that a customer reloading it wouldn't cost us another request.

What I forgot was that a parcel can arrive within that hour. Customers were seeing 'out for delivery' long after the parcel was at their door, and support got calls all morning. I reverted the change and wrote down plainly in the commit what I'd missed.

The next day I shipped a better version, where how long we kept a page depended on whether the parcel could have moved. A parcel on the road could wait 30 minutes, but one that was out for delivery got a fresh answer every time. I added tests for it, too. In the afternoons we went from 140 requests a minute to 35, well under the limit.

What I took from it is that I'd treated caching as a way to solve our rate limit, without asking what the customer needed to be true when they looked at the page. Now when I cache something, I start by asking how stale it can be before it misleads someone."
