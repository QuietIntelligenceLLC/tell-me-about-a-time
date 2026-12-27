The hardest bug I fixed was a wrong delivery day. Customers in California saw "arrives tomorrow" when the parcel was already at their door.

I worked on a parcel tracking site. Each scan of a parcel is stored with a time in UTC, the world standard time. The page took the date from that UTC time. A scan at 5:30 pm in Los Angeles is already the next day in UTC. So the page showed the wrong day for every scan after 5 pm in California.

[How did you find out about it? Who reported it, and how many people?]

[How did you find the cause?]

The tests were green, and that is what made it hard. The build machine also runs in UTC, so it never showed the problem. The test and the code had the same blind spot.

I changed the code to take the day from the time zone of the depot where the parcel was scanned. I also changed the test to run in three zones: Los Angeles, UTC and Tokyo. Now the test fails if someone brings the old mistake back.

[What happened after the fix? Did the complaints stop?]

[What do you do differently since then?]

*(4 blanks to fill. Each one is something git can't know. Everything else comes from commit 5b7f019.)*
