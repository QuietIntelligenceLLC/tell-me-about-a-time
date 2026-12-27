The deadline was the first Monday of December. We had to support three new carriers for the holiday season: PostNord, bpost and InPost. If they weren't ready, parcels for those carriers would have had no tracking at all during the busiest weeks of the year. I started on November 24th, so I had very little time.

First I decided to build one carrier at a time and keep each commit small. That way I always knew what worked and what didn't. Each carrier had its own surprise. PostNord has 14 statuses, and I had to map them to our own. bpost sends local time with no time zone. InPost's parcel lockers have opening times we had to handle. Earlier in the year I'd fixed a bug where our delivery day was wrong for evening scans in California, so I knew time zones were a trap and handled bpost with care.

Second, I didn't trust my own mocks, so I wrote contract tests that run against the carriers' real sandboxes. That showed me that InPost's sandbox takes about 12 seconds to answer, so I raised the timeout before it could hurt us.

Third, I didn't switch everything on at once. I released to 5% of parcels first, and once that looked fine, I switched it on for everybody. That was the same day, November 25th. A staged rollout is quick, and it let me move fast without betting everything on one step.

A week later, one carrier started returning 503 errors now and then. I added a retry that asks again up to three times with a short pause. We shipped the release on December 3rd, ahead of the deadline.

What I took from it is that pressure is where I most need small steps and real tests. Earlier this year I cached a page for an hour to fix a rate-limit problem. I'd forgotten that a parcel can be delivered within that hour, and I had to revert it. Since then I check what I'm assuming before I go fast, not after.
