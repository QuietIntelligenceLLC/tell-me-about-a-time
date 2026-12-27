"We had three new holiday carriers, PostNord, bpost and InPost, that all had to work before the first Monday of December. That's our busy season, so the date mattered.

I took them one at a time, starting each with a basic client and then handling its quirks. PostNord had 14 parcel states that I had to map to ours, bpost sent local time without a time zone, and InPost's lockers have an opening time.

I had the clients written over two days, November 24th and 25th, but I didn't want speed to mean switching everything on and hoping. I ran contract tests against all three carriers' sandboxes, and InPost's needed a longer wait, 12 seconds, so I adjusted for that. Then I turned the carriers on for just 5% of parcels, and later that day for everybody.

All three were live for everyone on November 25th, ahead of the deadline. The following week I also added a retry for when a carrier answers with a 503, trying three more times with a pause, and then we cut the release.

What I took from it is that under a deadline, I break the work into small pieces and still keep the safety steps, the tests and the gradual rollout."
