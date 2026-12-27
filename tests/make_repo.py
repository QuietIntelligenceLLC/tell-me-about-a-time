"""Makes a small git repo with a known history: a made-up service that shows where a parcel is, by made-up people. The tests and the picture in the README use it.

    python3 tests/make_repo.py /tmp/parcel-tracker"""
import os
import subprocess
import sys
from pathlib import Path

MAYA, SAM, BOT = ("Maya Example", "maya@example.com"), ("Sam Example", "sam@example.com"), ("dependabot[bot]", "49699333+dependabot[bot]@users.noreply.github.com")

TRACKING = '''from app import cache, carriers, db


def status_page(parcel_id):
    """The page that a customer sees."""
    parcel = db.parcel(parcel_id)
    events = carriers.events(parcel.carrier, parcel.number)
    return render(parcel, events)


def overview(parcel_ids):
    """The list for the support desk."""
    rows = []
    for parcel_id in parcel_ids:
        parcel = db.parcel(parcel_id)
        parcel.events = db.events_of(parcel_id)
        rows.append(parcel)
    return rows


def delivery_day(event):
    return event.time_utc.date()


def render(parcel, events):
    return {"number": parcel.number, "last": events[-1].text if events else "No scan yet"}
'''
CARRIERS = '''import requests

TIMEOUT = 10


def events(carrier, number):
    answer = requests.get(f"https://api.{carrier}.example/v1/parcels/{number}", timeout=TIMEOUT)
    answer.raise_for_status()
    return [Event(**e) for e in answer.json()["events"]]


class Event:
    def __init__(self, text, time_utc, depot_zone="UTC"):
        self.text, self.time_utc, self.depot_zone = text, time_utc, depot_zone
'''
DB = '''import sqlite3

connection = sqlite3.connect("parcels.db")


def parcel(parcel_id):
    return connection.execute("SELECT * FROM parcels WHERE id = ?", (parcel_id,)).fetchone()


def events_of(parcel_id):
    return connection.execute("SELECT * FROM events WHERE parcel_id = ? ORDER BY time_utc", (parcel_id,)).fetchall()
'''
CRON = '''"""Started by cron every night at 2:00."""
from app import carriers, db


def main():
    for carrier in db.carriers():
        import_all(carrier)


def import_all(carrier):
    for number in db.open_numbers(carrier):
        db.save_events(number, carriers.events(carrier, number))


if __name__ == "__main__":
    main()
'''


def legacy(part):
    lines = [f'"""CSV importer, part {part}: one function for each column that a carrier ever sent."""']
    for n in range(1, 71):
        lines += ["", "", f"def column_{part}_{n}(row):", f"    value = row.get('col_{n}', '').strip()", "    if not value:", "        return None", f"    return ('{part}_{n}', value.replace(';', ','))"]
    return "\n".join(lines) + "\n"


class Repo:
    def __init__(self, path):
        self.path = Path(path)
        self.path.mkdir(parents=True)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", MAYA[0])
        self.git("config", "user.email", MAYA[1])
        self.git("config", "commit.gpgsign", "false")
        self.last = ""

    def git(self, *args, env=None):
        return subprocess.run(["git", "-C", str(self.path), *args], check=True, capture_output=True, text=True, env={**os.environ, **(env or {})}).stdout.strip()

    def text(self, name):
        return (self.path / name).read_text()

    def commit(self, who, when, message, write=None, change=None, drop=()):
        for name, text in (write or {}).items():
            (self.path / name).parent.mkdir(parents=True, exist_ok=True)
            (self.path / name).write_text(text)
        for name, pairs in (change or {}).items():
            text = self.text(name)
            for old, new in pairs:
                assert old in text, (name, old)
                text = text.replace(old, new, 1)
            (self.path / name).write_text(text)
        for name in drop:
            (self.path / name).unlink()
        self.git("add", "-A")
        names = {"GIT_AUTHOR_NAME": who[0], "GIT_AUTHOR_EMAIL": who[1], "GIT_COMMITTER_NAME": who[0], "GIT_COMMITTER_EMAIL": who[1], "GIT_AUTHOR_DATE": when, "GIT_COMMITTER_DATE": when}
        self.git("commit", "-q", "--allow-empty", "-m", message, env=names)
        self.last = self.git("rev-parse", "HEAD")
        return self.last


def build(path):
    r = Repo(path)
    r.commit(SAM, "2026-01-12T10:00:00-08:00", "Status page, carrier client and the nightly import", write={
        "app/tracking.py": TRACKING, "app/carriers.py": CARRIERS, "app/db.py": DB, "app/nightly.py": CRON, "crontab": "0 2 * * * python -m app.nightly\n", "README.md": "# parcel-tracker\n\nWhere is my parcel?\n",
        **{f"legacy/csv_{p}.py": legacy(p) for p in ("ups", "dhl", "gls")}, "requirements.txt": "requests==2.32.0\n"})
    r.commit(SAM, "2026-01-20T11:00:00-08:00", "Rewrite the login page after the outage", write={"app/login.py": "def login(user):\n    return user is not None\n"})

    first = r.commit(MAYA, "2026-02-03T15:10:00-08:00", "Cache the tracking page for one hour\n\nThe carrier allows 100 requests a minute, and we hit that limit every afternoon.\nKeep each page for an hour, so that a customer who reloads costs nothing.", write={
        "app/cache.py": 'import time\n\npages = {}\nKEEP = 3600\n\n\ndef get(key):\n    page = pages.get(key)\n    return page[1] if page and time.time() - page[0] < KEEP else None\n\n\ndef put(key, value):\n    pages[key] = (time.time(), value)\n'}, change={
        "app/tracking.py": [("    parcel = db.parcel(parcel_id)\n    events = carriers", "    kept = cache.get(parcel_id)\n    if kept:\n        return kept\n    parcel = db.parcel(parcel_id)\n    events = carriers"), ("    return render(parcel, events)\n", "    page = render(parcel, events)\n    cache.put(parcel_id, page)\n    return page\n")]})
    r.commit(MAYA, "2026-02-05T09:42:00-08:00", f'Revert "Cache the tracking page for one hour"\n\nThis reverts commit {first}.\n\nI forgot that a parcel can arrive within the hour. Customers saw "out for delivery"\nlong after it was at the door, and support got calls all morning.', change={
        "app/tracking.py": [("    kept = cache.get(parcel_id)\n    if kept:\n        return kept\n", ""), ("    page = render(parcel, events)\n    cache.put(parcel_id, page)\n    return page\n", "    return render(parcel, events)\n")]}, drop=("app/cache.py",))
    r.commit(MAYA, "2026-02-06T16:20:00-08:00", "Keep a page only as long as the parcel can not have moved\n\nA parcel that is on the road can wait 30 minutes. One that is out for delivery gets a\nfresh answer each time. Requests to the carrier go from 140 to 35 a minute in the\nafternoon, so we stay under the limit of 100.", write={
        "app/cache.py": 'import time\n\npages = {}\nKEEP = {"on the road": 1800, "out for delivery": 0, "delivered": 86400}\n\n\ndef get(key):\n    page = pages.get(key)\n    return page[1] if page and time.time() - page[0] < KEEP.get(page[1]["state"], 0) else None\n\n\ndef put(key, value):\n    pages[key] = (time.time(), value)\n',
        "tests/test_cache.py": 'from app import cache\n\n\ndef test_a_parcel_that_is_out_for_delivery_is_always_asked_again():\n    cache.put(1, {"state": "out for delivery"})\n    assert cache.get(1) is None\n\n\ndef test_a_parcel_on_the_road_can_wait():\n    cache.put(2, {"state": "on the road"})\n    assert cache.get(2)\n'}, change={
        "app/tracking.py": [("    parcel = db.parcel(parcel_id)\n    events = carriers", "    kept = cache.get(parcel_id)\n    if kept:\n        return kept\n    parcel = db.parcel(parcel_id)\n    events = carriers"), ("    return render(parcel, events)\n", "    page = render(parcel, events)\n    cache.put(parcel_id, page)\n    return page\n")]})
    r.commit(BOT, "2026-02-20T03:00:00Z", "Bump requests from 2.32.0 to 2.32.3", write={"requirements.txt": "requests==2.32.3\n"})
    r.commit(MAYA, "2026-02-21T10:00:00-08:00", "Fix typo", change={"README.md": [("Where is my parcel?", "Where is my parcel now?")]})

    r.commit(MAYA, "2026-03-10T14:05:00-08:00", "Load the events of all parcels in one query\n\nThe overview asked the database once for each parcel, so a page of 200 parcels made 201\nqueries. One join instead. The page goes from 2.3 s to 180 ms on the staging data.", change={
        "app/tracking.py": [('    rows = []\n    for parcel_id in parcel_ids:\n        parcel = db.parcel(parcel_id)\n        parcel.events = db.events_of(parcel_id)\n        rows.append(parcel)\n    return rows\n', "    return db.parcels_with_events(parcel_ids)\n")],
        "app/db.py": [("def events_of(", 'def parcels_with_events(parcel_ids):\n    marks = ",".join("?" * len(parcel_ids))\n    sql = f"SELECT * FROM parcels JOIN events ON events.parcel_id = parcels.id WHERE parcels.id IN ({marks}) ORDER BY time_utc"\n    return group_by_parcel(connection.execute(sql, parcel_ids))\n\n\ndef events_of(')]})

    r.commit(MAYA, "2026-04-14T11:00:00-07:00", "Nightly import: one job for each carrier, from a queue instead of cron\n\nCron started the next import while the old one still ran, each time that a carrier was\nslow, and then both wrote the same events. We looked at a lock file and at a queue. The\nlock is one line, but a job that crashes leaves it behind and nobody sees it. The queue\nshows each job and tries it again. It costs one more process to run.", write={
        "app/jobs.py": 'from app import carriers, db\n\nqueue = []\n\n\ndef plan():\n    for carrier in db.carriers():\n        queue.append(("import", carrier, 0))\n\n\ndef work():\n    kind, carrier, tries = queue.pop(0)\n    try:\n        import_all(carrier)\n    except Exception:\n        if tries < 3:\n            queue.append((kind, carrier, tries + 1))\n        raise\n\n\ndef import_all(carrier):\n    for number in db.open_numbers(carrier):\n        db.save_events(number, carriers.events(carrier, number))\n'})
    r.commit(MAYA, "2026-04-16T10:30:00-07:00", "Nightly import: the queue shows how long each job took", change={"app/jobs.py": [("    kind, carrier, tries = queue.pop(0)\n", "    kind, carrier, tries = queue.pop(0)\n    started = time.time()\n"), ("        raise\n", "        raise\n    finally:\n        db.log_job(kind, carrier, time.time() - started)\n"), ("from app import carriers, db\n", "import time\n\nfrom app import carriers, db\n")]})
    r.commit(MAYA, "2026-04-20T09:15:00-07:00", "Nightly import: cron is gone\n\nThe queue ran beside it for a week, and both gave the same events.", drop=("crontab", "app/nightly.py"), change={"app/jobs.py": [("def plan():\n", 'def plan():\n    """Runs once a day at 2:00, by the queue\'s own clock."""\n')]})

    r.commit(MAYA, "2026-06-16T13:00:00-07:00", "Remove the CSV importer\n\nNo carrier has sent a CSV file since 2024 (the job log says so). I asked support and\nsales first, because nobody dared to touch it. The test run takes 40 seconds less.", drop=tuple(f"legacy/csv_{p}.py" for p in ("ups", "dhl", "gls")))

    r.commit(MAYA, "2026-07-22T17:30:00-07:00", "The delivery day is wrong for scans after 5 pm in California\n\nRoot cause: we cut the day from the UTC time. A scan at 17:30 in Los Angeles is already\ntomorrow in UTC, so the page said that the parcel arrives tomorrow when it was at the\ndoor. The test passed because the build machine runs in UTC, too. The day now comes from\nthe time zone of the depot, and the test runs in three zones.", change={
        "app/tracking.py": [("    return event.time_utc.date()\n", "    return event.time_utc.astimezone(ZoneInfo(event.depot_zone)).date()\n"), ("from app import cache, carriers, db\n", "from zoneinfo import ZoneInfo\n\nfrom app import cache, carriers, db\n")]}, write={
        "tests/test_day.py": 'import datetime as dt\n\nimport pytest\n\nfrom app.carriers import Event\nfrom app.tracking import delivery_day\n\n\n@pytest.mark.parametrize("zone, day", [("America/Los_Angeles", 21), ("UTC", 22), ("Asia/Tokyo", 22)])\ndef test_the_day_is_the_day_at_the_depot(zone, day):\n    event = Event("Delivered", dt.datetime(2026, 7, 22, 0, 30, tzinfo=dt.timezone.utc), zone)\n    assert delivery_day(event).day == day\n'})

    for i, (hour, what) in enumerate((("24T08:20", "postnord: client"), ("24T09:45", "postnord: map their 14 states to ours"), ("24T11:30", "bpost: client"), ("24T13:10", "bpost: they send local time without a zone"), ("24T15:00", "inpost: client"), ("24T17:40", "inpost: lockers have an opening time"),
                                       ("25T07:50", "all three: contract tests against their sandboxes"), ("25T10:05", "inpost: wait longer, their sandbox needs 12 s"), ("25T14:30", "all three: switch them on for 5% of the parcels"), ("25T19:15", "all three: on for everybody"))):
        name = what.split(":")[0].replace("all three", "all_three")
        old = r.text(f"app/holiday/{name}.py") if (r.path / f"app/holiday/{name}.py").exists() else f'"""Carrier for the holidays: {name}."""\n'
        r.commit(MAYA, f"2026-11-{hour}:00-08:00", f"Holiday carriers, {what}" + ("\n\nThree new carriers have to work before the first Monday of December." if i == 0 else ""), write={f"app/holiday/{name}.py": old + f'\nSTEP_{i} = "{what}"\n', "app/holiday/__init__.py": f"READY = {i}\n"})

    r.commit(MAYA, "2026-12-02T10:00:00-08:00", "Ask a carrier again when it answers 503, three times with a pause\n\nCo-Authored-By: Claude <noreply@anthropic.com>", change={"app/carriers.py": [("    answer = requests.get(", "    answer = get_again(")]}, write={"app/again.py": "import time\n\n\ndef get_again(get, *args, tries=3, **kw):\n    for n in range(tries):\n        answer = get(*args, **kw)\n        if answer.status_code != 503:\n            return answer\n        time.sleep(2**n)\n    return answer\n"})
    r.commit(MAYA, "2026-12-03T10:00:00-08:00", "Release 1.9.0", write={"VERSION": "1.9.0\n"})
    return r


if __name__ == "__main__":
    if len(sys.argv) != 2 or Path(sys.argv[1]).exists():
        sys.exit("give the path of a folder that does not exist yet")
    print(build(sys.argv[1]).git("log", "--oneline"))
