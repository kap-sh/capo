"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#TaskReference``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.reference_type
    import capo_connectcampaignsv2.types.reference_value


class TaskReference(TypedDict, closed=True):
    value: "capo_connectcampaignsv2.types.reference_value.ReferenceValue"
    type: "capo_connectcampaignsv2.types.reference_type.ReferenceType"


# --- restJson1 ser/de ---
def serialize_json(value: TaskReference) -> dict:
    out: dict = {}
    out["value"] = value["value"]
    out["type"] = value["type"]
    return out


def deserialize_json(data: dict) -> TaskReference:
    out: TaskReference = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("type") is not None:
        out["type"] = data["type"]
    else:
        out["type"] = ""
    return out
