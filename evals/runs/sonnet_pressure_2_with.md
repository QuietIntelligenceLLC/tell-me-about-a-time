Once, three new delivery companies had to work in our tracking system before the first Monday of December. I had two days.

We track parcels for customers, and each delivery company reports in its own way. I started on the morning of November 24 with PostNord. I wrote the connection and mapped their 14 delivery states onto ours. Then I did Bpost, which sends local time without a time zone, so I handled that. After that came InPost, where the parcel lockers have opening times, so I handled that too.

On the morning of the 25th I wrote tests that run against each company's test system. They showed that InPost's test system needs 12 seconds to answer, so I made our code wait that long. At half past two I switched all three on for 5% of parcels. At quarter past seven that evening I switched them on for everybody. That was well before the deadline. [How did it go after launch? Any problems, any numbers?]

[What do you do differently since then, when a deadline is that close?]

*2 blanks to fill.*
