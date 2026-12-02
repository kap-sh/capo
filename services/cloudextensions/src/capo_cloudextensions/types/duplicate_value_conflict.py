"""Generated from Smithy shape ``com.amazonaws.cloudextensions#DuplicateValueConflict``."""

from typing_extensions import NotRequired, TypedDict


class DuplicateValueConflict(TypedDict, closed=True):
    field: "str"
    """The name of the field causing a conflict."""
    value: "str"
    """The value of the conflicting field."""
    conflicts_with: NotRequired["str"]
    """The identifier of the conflicting item."""


# --- restJson1 ser/de ---
def serialize_json(value: DuplicateValueConflict) -> dict:
    out: dict = {}
    out["field"] = value["field"]
    out["value"] = value["value"]
    if "conflicts_with" in value:
        out["conflictsWith"] = value["conflicts_with"]
    return out


def deserialize_json(data: dict) -> DuplicateValueConflict:
    out: DuplicateValueConflict = {}  # type: ignore[typeddict-item]
    if data.get("field") is not None:
        out["field"] = data["field"]
    else:
        out["field"] = ""
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("conflictsWith") is not None:
        out["conflicts_with"] = data["conflictsWith"]
    return out
