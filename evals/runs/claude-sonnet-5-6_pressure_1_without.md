"At the end of November I had to get three new carriers, PostNord, bpost and InPost, working before the first Monday of December, for the holidays.

I took them one at a time, in small commits: first the client, then that carrier's quirks. PostNord had 14 states that I had to map to ours. bpost sent local times without a time zone. InPost's lockers had opening times, and its sandbox needed 12 seconds, so I had to wait longer for it.

The deadline was tight, but I didn't want to just flip it on. I wrote contract tests against all three sandboxes, then switched the carriers on for 5% of parcels first, and for everybody later that day.

I started on the morning of November 24th and had all three on for everybody on the evening of the 25th, ahead of the deadline.

What I took from it is that under pressure, breaking the work into small steps and still doing a staged rollout is how I move fast without gambling."
