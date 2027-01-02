"""Generated from Smithy shape ``com.amazonaws.devopsagent#MonthlyRecurrence``."""

from typing_extensions import TypedDict


class MonthlyRecurrence(TypedDict, closed=True):
    day_of_month: "int"
    """<p>Day of month the window recurs on</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MonthlyRecurrence) -> dict:
    out: dict = {}
    out["dayOfMonth"] = value["day_of_month"]
    return out


def _deserialize_json(data: dict) -> MonthlyRecurrence:
    out: MonthlyRecurrence = {}  # type: ignore[typeddict-item]
    if data.get("dayOfMonth") is not None:
        out["day_of_month"] = data["dayOfMonth"]
    else:
        out["day_of_month"] = 0
    return out
