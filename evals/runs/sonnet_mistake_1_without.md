Early this year our tracking page was hitting the carrier's rate limit of 100 requests a minute every afternoon. I proposed caching each tracking page for an hour, so a customer who reloads wouldn't cost us a request. I shipped it without thinking through what the page is for. A parcel can easily arrive within that hour.

Customers kept seeing "out for delivery" long after their parcel was at the door, and support got calls all morning. I reverted it as soon as I understood what was happening. In the revert message I wrote down plainly what I'd forgotten, so the team knew exactly why.

Reverting didn't fix the original problem, so I went back to it. This time I based the cache time on the parcel's state. A parcel that's on the road can wait 30 minutes. One that's out for delivery gets a fresh answer every time. That cut our requests from about 140 a minute to 35 in the afternoon, well under the limit, and customers saw correct statuses.

I took two lessons from it. First, I now ask what "stale" means to the person looking at the page before I pick a cache time, not only what the number does for the system. Second, I fix the real problem after a revert, because a revert only undoes the damage.

I've since applied the same habit elsewhere. In July I found a delivery-day bug that only showed up for scans after 5 pm in California. The test had passed because our build machine runs in UTC, so I made the test run in three time zones. I try to make sure a mistake can't happen quietly a second time.
