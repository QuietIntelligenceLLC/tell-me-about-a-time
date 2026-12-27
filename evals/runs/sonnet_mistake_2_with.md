I once made a page load faster by caching it for an hour. It showed customers stale delivery status.

I worked on a parcel tracking site. Our carrier lets us make 100 requests a minute, and every afternoon we hit that limit. So I cached each tracking page for an hour, which meant a customer who reloaded cost us nothing.

I forgot one thing: a parcel can arrive within that hour. Customers kept seeing "out for delivery" long after the parcel was at their door. Support got calls all morning. [How did you find out, and how did you work out the cause?] [How many customers or calls?]

I reverted the change right away. That was about two days after I shipped it. Then I fixed the real problem. I kept the cache, but only as long as the parcel can't have moved. A parcel on the road can wait 30 minutes. One that is out for delivery always gets a fresh answer. I added tests for both cases. Requests to the carrier dropped from 140 to 35 a minute in the afternoon, so we stayed under the limit.

[What do you do differently since then?]

*3 blanks to fill in.*
