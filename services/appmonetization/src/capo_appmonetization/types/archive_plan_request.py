"""Generated from Smithy shape ``com.amazonaws.appmonetization#ArchivePlanRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.plan_id


class ArchivePlanRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    plan_id: "capo_appmonetization.types.plan_id.PlanId"
    """The identifier of the plan. We generate this value when you create the plan. It is unique within the app and is never reused. Treat it as opaque."""


# --- restJson1 ser/de ---
def serialize_json(value: ArchivePlanRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ArchivePlanRequest:
    out: ArchivePlanRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("planId") is not None:
        out["plan_id"] = data["planId"]
    else:
        out["plan_id"] = ""
    return out
