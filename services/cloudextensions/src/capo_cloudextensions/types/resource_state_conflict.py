"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ResourceStateConflict``."""

from typing_extensions import NotRequired, TypedDict


class ResourceStateConflict(TypedDict, closed=True):
    state: NotRequired["str"]
    """The state of the resource that conflicts with the request."""
    problem: NotRequired["str"]
    """The problem caused by the resource's state."""


# --- restJson1 ser/de ---
def serialize_json(value: ResourceStateConflict) -> dict:
    out: dict = {}
    if "state" in value:
        out["state"] = value["state"]
    if "problem" in value:
        out["problem"] = value["problem"]
    return out


def deserialize_json(data: dict) -> ResourceStateConflict:
    out: ResourceStateConflict = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        out["state"] = data["state"]
    if data.get("problem") is not None:
        out["problem"] = data["problem"]
    return out
