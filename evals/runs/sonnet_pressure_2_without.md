Last year we had to add three new carriers, PostNord, bpost and InPost, before the first Monday of December. That's the start of the holiday rush, so the date couldn't move.

I split it up so I always knew where I stood. I wrote one carrier client at a time and committed each separately. Most of the time went on the quirks of each carrier. PostNord has 14 states, and I had to map them to our own. bpost sends local time with no time zone, so I had to handle that explicitly. InPost lockers have opening times, which we had to account for.

Before I switched anything on, I wrote contract tests against all three carriers' sandboxes. That's where I found that InPost's sandbox takes about 12 seconds to answer, so I raised our timeout. Under deadline pressure it's tempting to skip that kind of testing. But I'd rather find that on my own machine than in production.

Then I rolled out in steps. I turned all three on for 5% of parcels first, and once that looked fine, I turned them on for everybody the same day. A week later, after launch, I added a retry for when a carrier answers 503. It asks again three times, with a pause between tries. We shipped as 1.9.0 on December 3rd, ahead of the deadline.

What I took from it is that when time is short, I make the work small and checkable, and I test against the real thing before I put it in front of customers. That way I can move fast and still trust what I ship.
