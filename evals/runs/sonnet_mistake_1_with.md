I once cached a tracking page for too long, and customers saw the wrong delivery status.

I worked on a parcel tracking site. Every afternoon we hit the carrier's limit of 100 requests a minute. So I kept each tracking page for an hour, and a customer who reloaded cost us nothing.

I forgot that a parcel can arrive within that hour. Customers kept seeing "out for delivery" long after the parcel was at their door, and support got calls all morning. [How did you find out, and how quickly?]

I reverted the change. Then I built a version where the time we keep a page depends on the parcel's state. A parcel on the road can wait 30 minutes. One that's out for delivery always gets a fresh answer. I added tests for both cases. Requests to the carrier dropped from 140 to 35 a minute in the afternoon, so we stayed under the limit.

[What do you do differently since then?]

2 blanks to fill in. The AI co-author is on a different commit (the 503 retry), so it doesn't affect this story.
