Last November, I had to get three new shipping carriers working in our parcel tracker before the first Monday of December. The carriers were PostNord, bpost and InPost. [Why did that date matter? What was at stake?]

I took them one at a time, over two days. For PostNord, I wrote the client and mapped their 14 delivery states onto ours. For bpost, I wrote the client and then fixed a problem: they send local time with no time zone. For InPost, I wrote the client and added support for parcel lockers, which have opening times.

Then, before anything went live, I wrote contract tests against all three carriers' test servers. They caught that InPost's test server needs 12 seconds to answer, so I made our client wait longer.

I didn't switch everything on at once. I turned the three carriers on for 5% of parcels first. [What did you watch for during that 5%?] That evening I turned them on for everybody. Overall it was ten small commits, and each one was a step I could check.

[What do you do differently on a deadline since then?]

*3 blanks to fill.*
