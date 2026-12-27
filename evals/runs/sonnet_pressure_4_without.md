A few weeks ago we had to add three new carriers (PostNord, bpost and InPost) before the first Monday of December, because the holiday volume was coming. The deadline was fixed, and the parcel tracker is something customers check constantly in that season, so I couldn't afford to ship something shaky.

I split the work by carrier, so I could finish and test each one before starting the next. For every carrier I wrote the client first and then dealt with whatever was odd about it. PostNord has 14 states, and I had to map each one to ours. bpost sends local time with no time zone. InPost's lockers have opening times, and their sandbox needs 12 seconds to answer, so I raised our timeout. I'd been bitten by a time zone bug earlier this year, where the delivery day was wrong for scans after 5 pm in California. That's why I handled the bpost time zone problem straight away.

Before turning anything on, I wrote contract tests against all three sandboxes. Then I switched the carriers on for 5% of parcels first, and once that looked fine, I switched them on for everybody. I did all of that in about two days, well ahead of the deadline.

A week later I added a retry for when a carrier answers 503, three attempts with a pause between them. I'd rather harden it once real traffic showed me how the carriers behave than guess at it up front.

What I took from it is that pressure is easier to handle if you make the work small and checkable. I did one carrier at a time, tested each against the real sandboxes, and rolled out gradually. That way, even with a hard deadline, I always knew what was working and what wasn't.
