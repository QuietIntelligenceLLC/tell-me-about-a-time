Last November we had to add three new carriers, PostNord, bpost and InPost, to our parcel tracker before the first Monday of December. That's when holiday volume hits, and the deadline couldn't move.

I split the work into small pieces and did one carrier at a time. For each one I wrote the client, then dealt with whatever was odd about that carrier. PostNord has 14 shipment states, so I mapped them to our own. bpost sends local time with no time zone, which would have given us wrong delivery days. I'd already been burned by that kind of bug in July, when scans after 5 pm in California showed the wrong delivery day. InPost lockers have opening times, so I handled those too.

Before I switched anything on, I wrote contract tests against all three carriers' sandboxes. That's how I found that InPost's sandbox takes about 12 seconds to answer, so I raised the timeout instead of finding out in production.

Then I rolled out carefully. I turned the carriers on for 5% of parcels first, watched it, and then turned them on for everyone the same day. After launch I saw that carriers sometimes answer 503, so I added a retry, three attempts with a pause. We released 1.9.0 in early December, ahead of the deadline.

Pressure makes me want to skip checks, so I break the work into small steps, test against the real systems, and roll out gradually. That way I could move fast without gambling on the launch.
