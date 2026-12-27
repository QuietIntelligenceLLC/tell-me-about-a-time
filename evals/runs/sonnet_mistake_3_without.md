Early this year our tracking page was hitting the carrier's rate limit of 100 requests a minute every afternoon. I added a cache that kept each page for an hour, so a customer who reloaded wouldn't cost us a request. It was a small change, and I shipped it.

I'd forgotten that a parcel can arrive within that hour. Customers kept seeing "out for delivery" long after their parcel was at the door, and support took calls about it all morning. I reverted it the next day.

I didn't want to drop the problem, because the rate limit was still real. So I made the cache depend on how likely the parcel was to have moved. A parcel that's on the road can wait 30 minutes. One that's out for delivery gets a fresh answer every time. That brought our requests to the carrier from 140 a minute down to 35 in the afternoon, well under the limit, and customers saw correct statuses.

My mistake was that I'd fixed the number I was looking at without asking what the data meant to the customer. Now, before I cache or batch anything, I ask how stale the data can be before someone gets hurt. I also check changes more carefully before they reach everyone. When we added three new carriers for the holidays, I switched them on for 5% of parcels first and only then for everybody. I also had a test that passed only because the build machine ran in UTC, so I changed it to run in three time zones.
