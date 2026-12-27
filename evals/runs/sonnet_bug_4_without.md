The hardest bug I've fixed was a delivery-date bug on a parcel tracking page. It was hard because nothing told me it was broken.

Customers in California who got a scan after 5 pm saw "arrives tomorrow" on the page, when the parcel was already at their door. It only happened for part of the day and only in some places. The code gave the right answer for most scans, so nothing looked wrong until a customer pointed it out.

The cause was that we took the delivery day from the UTC timestamp. A scan at 17:30 in Los Angeles is already the next day in UTC, so the page showed the wrong date.

The test suite made it worse. We did have a test for this, and it passed. But our build machine runs in UTC, so the test used the same wrong assumption as the code. The test was green because it ran in the one time zone where the bug can't happen.

The fix was in two parts:
- **The code:** the day now comes from the time zone of the depot where the scan happened, not from UTC.
- **The test:** it now runs in three time zones, so it would fail if the bug came back.

I took two things from it. A passing test only proves something if the test environment can actually produce the failure. And I now treat "works on my machine, and on the build machine" as a warning sign when the code touches dates and times.
