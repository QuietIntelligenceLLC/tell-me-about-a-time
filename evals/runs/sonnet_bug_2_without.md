The hardest bug I fixed was a wrong delivery day on our tracking page. Customers in California saw "arrives tomorrow" for parcels that were already at their door.

It only happened for scans after 5 pm Pacific. I couldn't reproduce it on my machine, and the test for that code was green. A 17:30 scan in Los Angeles is already the next day in UTC. We were taking the delivery day from the UTC time, so the page showed tomorrow's date.

The reason I didn't see it earlier was the test. It passed because our build machine runs in UTC, so the code and the test both used the same wrong assumption. The bug was hidden by the environment, not by the logic.

I changed the code to take the day from the time zone of the depot where the parcel was scanned, not from UTC. I also changed the test to run in three different time zones. That way it fails on any machine if someone brings the assumption back.

What I took from it is that a green test only proves something if the test environment can differ from the happy path. Now when I write anything that involves dates, I ask myself which time zone the test is running in.
