"""Generated from Smithy shape ``com.amazonaws.appmonetization#ArchivePlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.plan_id


class ArchivePlanResponse(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the archived plan belonged to."""
    plan_id: "capo_appmonetization.types.plan_id.PlanId"
    """The server-generated identifier of the archived plan."""


# --- restJson1 ser/de ---
def serialize_json(value: ArchivePlanResponse) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    out["planId"] = value["plan_id"]
    return out


def deserialize_json(data: dict) -> ArchivePlanResponse:
    out: ArchivePlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("planId") is not None:
        out["plan_id"] = data["planId"]
    else:
        out["plan_id"] = ""
    return out
