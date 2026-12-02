"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetMetricRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.metric_id
    import capo_appmonetization.types.plan_stage
    import capo_appmonetization.types.request_scope


class GetMetricRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    metric_id: "capo_appmonetization.types.metric_id.MetricId"
    """The ID of the metric to retrieve."""
    stage: NotRequired["capo_appmonetization.types.plan_stage.PlanStage"]
    """The offering stage to read the metric from: DRAFT (the latest draft) or PUBLISHED (the offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft."""


# --- restJson1 ser/de ---
def serialize_json(value: GetMetricRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetMetricRequest:
    out: GetMetricRequest = {}  # type: ignore[typeddict-item]
    return out
