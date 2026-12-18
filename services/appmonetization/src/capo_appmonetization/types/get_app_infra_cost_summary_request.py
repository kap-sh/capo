"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetAppInfraCostSummaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.cost_type
    import capo_appmonetization.types.infra_cost_summary_dimension
    import capo_appmonetization.types.infra_cost_summary_filter_by
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.timestamp


class GetAppInfraCostSummaryRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    started_at: "capo_appmonetization.types.timestamp.Timestamp"
    """Start of the reporting window."""
    ended_at: "capo_appmonetization.types.timestamp.Timestamp"
    """End of the reporting window. Must be after startedAt, at most 720 hours after it, and not in the future."""
    cost_type: "capo_appmonetization.types.cost_type.CostType"
    """Specifies which cost data to return."""
    group_by: NotRequired[
        "capo_appmonetization.types.infra_cost_summary_dimension.InfraCostSummaryDimension"
    ]
    """The breakdown dimension. Defaults to SERVICE when omitted."""
    filter_by: NotRequired[
        "capo_appmonetization.types.infra_cost_summary_filter_by.InfraCostSummaryFilterBy"
    ]
    """Filter constraints keyed by dimension. A filter dimension may differ from groupBy."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def serialize_json(value: GetAppInfraCostSummaryRequest) -> dict:
    out: dict = {}
    import capo_appmonetization.types.timestamp

    out["startedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["started_at"]
    )
    import capo_appmonetization.types.timestamp

    out["endedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["ended_at"]
    )
    import capo_appmonetization.types.cost_type

    out["costType"] = capo_appmonetization.types.cost_type.serialize_json(
        value["cost_type"]
    )
    if "group_by" in value:
        import capo_appmonetization.types.infra_cost_summary_dimension

        out["groupBy"] = (
            capo_appmonetization.types.infra_cost_summary_dimension.serialize_json(
                value["group_by"]
            )
        )
    if "filter_by" in value:
        import capo_appmonetization.types.infra_cost_summary_filter_by

        out["filterBy"] = (
            capo_appmonetization.types.infra_cost_summary_filter_by.serialize_json(
                value["filter_by"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetAppInfraCostSummaryRequest:
    out: GetAppInfraCostSummaryRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("startedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["started_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["startedAt"]
        )
    else:
        import datetime

        out["started_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("endedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["ended_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["endedAt"]
        )
    else:
        import datetime

        out["ended_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("costType") is not None:
        import capo_appmonetization.types.cost_type

        out["cost_type"] = capo_appmonetization.types.cost_type.deserialize_json(
            data["costType"]
        )
    else:
        import typing

        out["cost_type"] = typing.cast(
            "capo_appmonetization.types.cost_type.CostType", ""
        )
    if data.get("groupBy") is not None:
        import capo_appmonetization.types.infra_cost_summary_dimension

        out["group_by"] = (
            capo_appmonetization.types.infra_cost_summary_dimension.deserialize_json(
                data["groupBy"]
            )
        )
    if data.get("filterBy") is not None:
        import capo_appmonetization.types.infra_cost_summary_filter_by

        out["filter_by"] = (
            capo_appmonetization.types.infra_cost_summary_filter_by.deserialize_json(
                data["filterBy"]
            )
        )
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
