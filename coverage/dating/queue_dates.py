"""Choose both clock hours for each date check."""

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from audit import inventory, primary
from frame import save


def hour(day, clock):
    local = datetime.fromisoformat(day + "T" + clock).replace(
        tzinfo=ZoneInfo("America/New_York")
    )
    return local.astimezone(timezone.utc).strftime("%Y%m%d_%H00")


def reason(p):
    if p["ref"] == primary:
        return "validation"
    if (
        p["previous"]
        or p["notice"]
        or p["known"]
        or p["words"] < 500
        or not p["time"]
    ):
        return
    if p["first"] <= p["score"]:
        return
    margin = p["first"] - max(p["score"], p["second"])
    if p["date"][4:] == p["proposal"][4:]:
        return "same_month_day"
    if p["date"][-2:] == p["proposal"][-2:] and margin >= 6:
        return "same_day_number"
    if p["gap"] >= 2 and p["scheduled"] and margin >= 12:
        return "future"


def main():
    output = []
    controls = []
    for p in inventory():
        tag = reason(p)
        item = dict(
            url=p["ref"],
            code=p["show"],
            date=p["date"],
            time=p["time"],
            proposal=p["proposal"],
            own=p["score"],
            first=p["first"],
            shows=p["n_first"],
            second=p["second"],
            runner=p["runner"],
        )
        if p["known"]:
            controls.append(dict(**item, observed=p["known"]))
        if not tag:
            continue
        output.append(
            dict(
                **item,
                reason=tag,
                rid=p["rid"],
                sha=p["sha"],
                listed=hour(p["date"], p["time"]),
                suggested=hour(p["proposal"], p["time"])
            )
        )
    save("initial", output)
    save("cnn_dating_validation", controls)
    print(len(output))


if __name__ == "__main__":
    main()
