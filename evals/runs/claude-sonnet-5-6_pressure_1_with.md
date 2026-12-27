I had to get three new carriers working in our parcel tracker before a holiday deadline. They had to work before the first Monday of December.

I started with the first carrier. I wrote the client, the code that talks to their system, and mapped their 14 parcel states to ours. Then I did the second one, which sent local times without a time zone, so I had to handle that. For the third, I added opening times for its parcel lockers.

Then I added contract tests for all three against their test systems. These check that both sides still agree on the data. One test system needed 12 seconds, so I made us wait longer.

I didn't switch everything on for everybody at once. I started with 5% of parcels. [What did you check before going further?] Later that day, on November 25th, I turned all three on for everybody, ahead of the deadline.

[How did it go over the holidays?]

[What was the hardest part of the pressure for you, and how did you handle it?]

[What do you do differently since then?]

---

4 blanks to fill before tomorrow.

Separate from the interview, and urgent: `app/carriers.py` passes the URL to `get_again` where it expects the request function (`requests.get`), so every call through `events()` will fail with a `TypeError`. That came in with `f157d46`, just before release 1.9.0. I changed nothing.
