"We had a hard deadline: three new carriers, PostNord, bpost and InPost, had to be working before the first Monday of December, for the holidays.

I took them one at a time. For each one I started with the client, then dealt with what was different about it. PostNord had 14 parcel states that I had to map to ours. bpost sent local time without a time zone. InPost's lockers had opening times we had to account for.

Before switching anything on, I added contract tests for all three against their sandboxes. InPost's sandbox needed 12 seconds, so I made our client wait longer. Then, even with the deadline, I didn't turn them on for everyone at once. I started with 5% of parcels, and later that day switched them on for everybody.

All three were on in late November, ahead of the deadline. The following week I also added a retry, so that when a carrier answers with a 503, we pause and ask again, up to three times.

What I took from it is that under pressure I break the work into small pieces, and I still keep the safety steps, like testing and a gradual rollout."
