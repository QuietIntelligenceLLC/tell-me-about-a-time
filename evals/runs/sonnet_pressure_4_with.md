Last November I had to add three new delivery carriers to our parcel tracker before the first Monday of December. That was PostNord, bpost and InPost. I had about two days.

We track parcels by pulling status updates from each carrier's system. Each new carrier had to work before the holiday rush. [Why was the deadline fixed? What happened if you missed it?]

I did one carrier at a time and committed after each step. On the first morning I wrote the PostNord client. Then I mapped their 14 delivery states onto ours. After that I did bpost, and found they send local time with no time zone, so I had to handle that. In the afternoon I started InPost. Their parcel lockers have opening times, so I added those that evening.

On the second morning I wrote tests that run against all three carriers' test systems. Those showed that InPost's test system needs 12 seconds to answer, so I made us wait longer. Then I switched the three carriers on for 5% of parcels. About five hours later I switched them on for everybody. [What did you check during those five hours? Did anything go wrong?]

[How did it end? Did all three carriers work on the first Monday of December?]

[What do you do differently since then?]

*4 blanks to fill in.*
