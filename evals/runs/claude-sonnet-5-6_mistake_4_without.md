"In February I was working on our parcel tracking page. The carrier allows 100 requests a minute, and we were hitting that limit every afternoon, so I cached each tracking page for an hour.

The mistake was that I forgot a parcel can arrive within that hour. Customers saw 'out for delivery' long after the parcel was at their door, and support got calls all morning. I reverted the change and wrote in the commit exactly what I had missed.

The rate limit was still a real problem, so the next day I came at it differently. Instead of one expiry time for everything, I based it on how likely the parcel was to have moved. A parcel on the road could be cached for 30 minutes, but one that was out for delivery got a fresh answer every time. I added tests for it too, which my first attempt didn't have. Requests in the afternoon went from 140 a minute to 35, well under the limit.

What I took from it is that caching isn't only a performance decision. It's a decision about how out of date the information is allowed to be, and the answer depends on what the customer is waiting for. That's the question I ask first now."
