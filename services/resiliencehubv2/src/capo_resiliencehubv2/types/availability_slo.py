"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#AvailabilitySlo``."""

from typing_extensions import NotRequired, TypedDict


class AvailabilitySlo(TypedDict, closed=True):
    target: NotRequired["float"]
    """<p>The target availability percentage. Choose the value that matches how much downtime your service can tolerate. There's no default value. Valid values:</p> <ul> <li> <p>99.9 - Allows about 8.8 hours of downtime per year.</p> </li> <li> <p>99.95 - Allows about 4.4 hours of downtime per year.</p> </li> <li> <p>99.99 - Allows about 53 minutes of downtime per year.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AvailabilitySlo) -> dict:
    out: dict = {}
    if "target" in value:
        out["target"] = (
            "NaN"
            if value["target"] != value["target"]
            else "Infinity"
            if value["target"] == float("inf")
            else "-Infinity"
            if value["target"] == float("-inf")
            else value["target"]
        )
    return out


def _deserialize_json(data: dict) -> AvailabilitySlo:
    out: AvailabilitySlo = {}  # type: ignore[typeddict-item]
    if data.get("target") is not None:
        out["target"] = float(data["target"])
    return out
