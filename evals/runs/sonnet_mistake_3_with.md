I once cached a tracking page for too long, and customers saw old delivery news.

I worked on a parcel tracking site. We asked the carrier for each parcel's status, and the carrier let us make 100 requests a minute. Every afternoon we hit that limit. So I kept each page for an hour, and a customer who reloaded cost us nothing.

I forgot that a parcel can arrive within that hour. Customers saw "out for delivery" long after the parcel was at their door. Support got calls all morning. [How did you find out? Who told you?]

Two days later I took the change back. Then I made the cache depend on the parcel's state. A parcel on the road waits 30 minutes. One that is out for delivery gets a fresh answer every time. A delivered one can wait a day. I wrote a test for the out-for-delivery case, so it can't break again unnoticed.

The requests to the carrier went from 140 to 35 a minute in the afternoon, so we stayed under the limit of 100. [What do you do differently since then?]

*2 blanks to fill in.*
