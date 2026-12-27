"We track parcels through carrier APIs, and our carrier allowed 100 requests a minute. We were hitting that limit every afternoon, so I cached each tracking page for an hour.

What I forgot was that a parcel can arrive within that hour. Customers were seeing 'out for delivery' long after the parcel was at their door, and support got calls all morning. I reverted the change, and wrote in the revert exactly what I had missed.

Then I solved it properly. My first version treated every page the same, but how long you can safely keep a page depends on whether the parcel can have moved. A parcel on the road could be cached for 30 minutes, while one out for delivery got a fresh answer every time. I added tests for it too. Requests to the carrier dropped from 140 to 35 a minute in the afternoon, so we stayed under the limit without showing people stale delivery news.

What I took from it is that before I cache something, I ask how quickly it can change and what the customer sees if it's out of date. I'd been thinking about our rate limit, and I needed to be thinking about the person waiting for the parcel too."
