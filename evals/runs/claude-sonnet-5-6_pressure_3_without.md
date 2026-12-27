"We had three new carriers, PostNord, bpost and InPost, that had to be working before the first Monday of December, ahead of the holidays.

I took them one at a time and built each client, then dealt with what was different about it. PostNord had 14 parcel states that I had to map to ours. bpost sent local time without a zone, which I paid attention to because we'd had a bug before where time zones made us show the wrong delivery day. With InPost, I had to handle locker opening times.

The next morning I added contract tests for all three against their sandboxes, and found I needed a longer wait for InPost, because their sandbox took 12 seconds. Even with the deadline, I didn't switch everything on at once. I turned the carriers on for 5% of parcels first, and later that day turned them on for everybody.

That was November 25th, ahead of the deadline. What I take from it is that under pressure I break the work into small pieces, and I still keep the safety steps, like tests and a gradual rollout."
