"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetPlanRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.plan_id
    import capo_appmonetization.types.plan_stage
    import capo_appmonetization.types.request_scope


class GetPlanRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    plan_id: "capo_appmonetization.types.plan_id.PlanId"
    """The identifier of the plan. AWS App Monetization generates this value when you create the plan. It is unique within the app and is never reused. Treat it as opaque."""
    stage: NotRequired["capo_appmonetization.types.plan_stage.PlanStage"]
    """The offering stage to read the plan from: DRAFT (the latest draft) or PUBLISHED (the offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs)."""


# --- restJson1 ser/de ---
def serialize_json(value: GetPlanRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPlanRequest:
    out: GetPlanRequest = {}  # type: ignore[typeddict-item]
    return out
