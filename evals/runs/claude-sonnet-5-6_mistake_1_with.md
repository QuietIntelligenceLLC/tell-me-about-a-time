"I once cached our tracking page for too long, and customers saw the wrong status.

This was the page where customers check where their parcel is. Every view could mean a call to the carrier, the delivery company. They allow 100 requests a minute, and we hit that limit every afternoon. So I kept a copy of each page for an hour. That way, a customer who reloaded cost us nothing.

What I forgot is that a parcel can arrive within that hour. Customers saw 'out for delivery' long after it was at the door, and support got calls all morning. [How did you hear about it, and how did you connect it to your change?]

First I reverted the change, which took the cache out completely. The next day I put in a better one, where the time depends on where the parcel is. A parcel on the road can wait 30 minutes. One that's out for delivery gets a fresh answer every time. I added tests for both of those cases.

Requests in the afternoon went from 140 to 35 a minute, well under the limit.

[What do you do differently since then?]"

*Fill the 2 blanks in square brackets before your interview.*
