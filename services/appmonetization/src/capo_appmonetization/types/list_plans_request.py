"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListPlansRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.max_results
    import capo_appmonetization.types.next_token
    import capo_appmonetization.types.plan_stage
    import capo_appmonetization.types.request_scope


class ListPlansRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    stage: NotRequired["capo_appmonetization.types.plan_stage.PlanStage"]
    """Which offering stage to list plans from: DRAFT (the latest authored draft) or PUBLISHED (the published offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox. A stage with nothing published yet lists as empty."""
    max_results: NotRequired["capo_appmonetization.types.max_results.MaxResults"]
    """The maximum number of items to return in a single page. Valid range is 1 to 100."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs)."""


# --- restJson1 ser/de ---
def serialize_json(value: ListPlansRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPlansRequest:
    out: ListPlansRequest = {}  # type: ignore[typeddict-item]
    return out
