I once added a cache that was too aggressive, and customers saw wrong delivery statuses.

I work on a parcel tracking app. Our carrier lets us make 100 requests a minute, and we hit that limit every afternoon. So I cached each tracking page for an hour, which meant a customer who reloaded cost us nothing.

I forgot that a parcel can arrive within that hour. Customers saw "out for delivery" long after the parcel was at their door. Support got calls all morning. [How did you find out, and how long was it live before you pulled it?]

I reverted the change, two days after I shipped it. Then I rebuilt it with the status in mind. A parcel on the road can wait 30 minutes. A parcel out for delivery always gets a fresh answer. I also wrote tests for exactly that case.

Requests to the carrier went from 140 to 35 a minute in the afternoon, so we stayed under the limit. Customers also saw correct statuses again.

[What do you do differently since then?]

Two blanks to fill: how you found out and how long it was live, and what you do differently now.
