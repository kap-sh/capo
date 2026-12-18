"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListMetricsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.max_results
    import capo_appmonetization.types.next_token
    import capo_appmonetization.types.plan_stage
    import capo_appmonetization.types.request_scope


class ListMetricsRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    stage: NotRequired["capo_appmonetization.types.plan_stage.PlanStage"]
    """The offering stage to list metrics from: DRAFT (the latest authored draft) or PUBLISHED (the published offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox. A stage with nothing published lists as empty."""
    max_results: NotRequired["capo_appmonetization.types.max_results.MaxResults"]
    """The maximum number of items to return in a single page. Valid range is 1 to 100."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs)."""


# --- restJson1 ser/de ---
def serialize_json(value: ListMetricsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListMetricsRequest:
    out: ListMetricsRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("stage") is not None:
        import capo_appmonetization.types.plan_stage

        out["stage"] = capo_appmonetization.types.plan_stage.deserialize_json(
            data["stage"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("scope") is not None:
        import capo_appmonetization.types.request_scope

        out["scope"] = capo_appmonetization.types.request_scope.deserialize_json(
            data["scope"]
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_appmonetization.types.request_scope.RequestScope", ""
        )
    return out
