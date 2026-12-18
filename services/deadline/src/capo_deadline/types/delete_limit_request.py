"""Generated from Smithy shape ``com.amazonaws.deadline#DeleteLimitRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.limit_id


class DeleteLimitRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The unique identifier of the farm that contains the limit to delete."""
    limit_id: "capo_deadline.types.limit_id.LimitId"
    """The unique identifier of the limit to delete."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteLimitRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteLimitRequest:
    out: DeleteLimitRequest = {}  # type: ignore[typeddict-item]
    if data.get("farmId") is not None:
        out["farm_id"] = data["farmId"]
    else:
        out["farm_id"] = ""
    if data.get("limitId") is not None:
        out["limit_id"] = data["limitId"]
    else:
        out["limit_id"] = ""
    return out
