The hardest one I'd point to is a bug where our tracking page showed the wrong delivery day. For scans after 5 pm in California, the page could say a parcel was arriving tomorrow when it was already at the door.

The root cause was that we took the calendar date from the UTC timestamp. A 5:30 pm scan in Los Angeles is already the next day in UTC, so we were showing UTC's day instead of the customer's.

What made it tricky was that we had a passing test. The build machine also ran in UTC, so the test environment shared the same assumption as the code and couldn't expose it.

The fix itself was small: convert the timestamp to the depot's time zone before taking the date. The part I cared about just as much was the test, which I changed to check three zones: Los Angeles, UTC and Tokyo.

What I took from it is that a passing test only tells you about the conditions it ran under. With anything involving dates, I now ask which time zone the code is assuming, and I set it explicitly in the tests.
