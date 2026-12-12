"""Generated from Smithy shape ``com.amazonaws.dsql#Timespec``."""

from typing_extensions import TypedDict


class Timespec(TypedDict, closed=True):
    seconds: "int"
    """<p>The number of whole seconds since the Unix epoch (1970-01-01T00:00:00Z). The maximum value is 9999-12-31T23:59:59Z.</p>"""
    nanoseconds: "int"
    """<p>The number of nanoseconds after <code>seconds</code>. The default is 0.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Timespec) -> dict:
    out: dict = {}
    out["seconds"] = value["seconds"]
    out["nanoseconds"] = value.get("nanoseconds", 0)
    return out


def deserialize_json(data: dict) -> Timespec:
    out: Timespec = {}  # type: ignore[typeddict-item]
    if data.get("seconds") is not None:
        out["seconds"] = data["seconds"]
    else:
        out["seconds"] = 0
    if data.get("nanoseconds") is not None:
        out["nanoseconds"] = data["nanoseconds"]
    else:
        out["nanoseconds"] = 0
    return out
