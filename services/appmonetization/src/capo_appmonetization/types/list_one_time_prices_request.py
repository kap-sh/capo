"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListOneTimePricesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.plan_stage
    import capo_appmonetization.types.request_scope


class ListOneTimePricesRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app whose one-time prices are listed."""
    stage: NotRequired["capo_appmonetization.types.plan_stage.PlanStage"]
    """The offering stage to list one-time prices from: DRAFT (the latest authored draft) or PUBLISHED (the published offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox."""
    max_results: NotRequired["int"]
    """The maximum number of one-time prices to return in a single call. To retrieve the remaining results, make another call with the nextToken value that is returned in the response."""
    next_token: NotRequired["str"]
    """The pagination token that is returned by a previous call. Use it to retrieve the next page of results. Omit this parameter on the first call."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs)."""


# --- restJson1 ser/de ---
def serialize_json(value: ListOneTimePricesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListOneTimePricesRequest:
    out: ListOneTimePricesRequest = {}  # type: ignore[typeddict-item]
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
