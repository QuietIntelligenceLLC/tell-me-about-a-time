A few months ago our carrier's API was limiting us to 100 requests a minute, and we were hitting that limit every afternoon. I wanted a quick fix, so I cached each tracking page for an hour. That way a customer who reloaded the page wouldn't cost us another request.

What I forgot was that a parcel can arrive within that hour. Customers kept seeing "out for delivery" long after their parcel was already at the door. Support got calls about it all morning. I reverted the change two days after I shipped it, and I wrote in the commit message exactly what I had missed.

I didn't want to stop at the revert, because the rate limit was still a real problem. So I fixed it properly. I changed the cache so a page is kept only as long as the parcel can't have moved. A parcel that's on the road can wait 30 minutes. One that's out for delivery gets a fresh answer every time. That cut our requests to the carrier from about 140 a minute to about 35 in the afternoon, which put us well under the limit. Customers also saw correct statuses when it mattered most.

What I took from it is that I'd solved the problem on my side, the request count, without asking what the customer needs from that data. Now, before I cache anything, I ask how stale it can be and when staleness hurts. The answer is usually "it depends on the state", and the cache should follow that.
