Early this year our tracking page was hitting the carrier's rate limit of 100 requests a minute every afternoon. I proposed a fix: cache each tracking page for an hour, so a customer who reloads doesn't cost us a request. It was a small change and it looked safe.

I'd forgotten that a parcel can arrive within that hour. Customers kept seeing "out for delivery" long after their parcel was at the door. Support got calls all morning, and that's how I found out.

I reverted the change straight away, and the commit message says plainly what I got wrong. Then I fixed the actual problem. The cache lifetime now depends on the parcel's state. A parcel that's on the road can wait 30 minutes, but one that's out for delivery always gets a fresh answer. That took us from about 140 requests a minute to about 35 in the afternoon, so we're well under the limit without showing stale data.

I learned to ask what "stale" costs before I cache anything. For most data a stale answer is harmless, but here the freshest moment is the one the customer cares about most. I now check how the data changes, and who gets hurt when it's wrong, before I pick a cache lifetime.
