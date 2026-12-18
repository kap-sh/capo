"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetAppUsageSummaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.timestamp
    import capo_appmonetization.types.usage_summary_dimension
    import capo_appmonetization.types.usage_summary_filter_by


class GetAppUsageSummaryRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    started_at: "capo_appmonetization.types.timestamp.Timestamp"
    """Start of the reporting window."""
    ended_at: "capo_appmonetization.types.timestamp.Timestamp"
    """End of the reporting window. Must be after startedAt, at most 720 hours after it, and not in the future."""
    group_by: NotRequired[
        "capo_appmonetization.types.usage_summary_dimension.UsageSummaryDimension"
    ]
    """The breakdown dimension. Defaults to METRIC when omitted."""
    filter_by: NotRequired[
        "capo_appmonetization.types.usage_summary_filter_by.UsageSummaryFilterBy"
    ]
    """Filter constraints keyed by dimension. A filter dimension may differ from groupBy."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def serialize_json(value: GetAppUsageSummaryRequest) -> dict:
    out: dict = {}
    import capo_appmonetization.types.timestamp

    out["startedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["started_at"]
    )
    import capo_appmonetization.types.timestamp

    out["endedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["ended_at"]
    )
    if "group_by" in value:
        import capo_appmonetization.types.usage_summary_dimension

        out["groupBy"] = (
            capo_appmonetization.types.usage_summary_dimension.serialize_json(
                value["group_by"]
            )
        )
    if "filter_by" in value:
        import capo_appmonetization.types.usage_summary_filter_by

        out["filterBy"] = (
            capo_appmonetization.types.usage_summary_filter_by.serialize_json(
                value["filter_by"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetAppUsageSummaryRequest:
    out: GetAppUsageSummaryRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("groupBy") is not None:
        import capo_appmonetization.types.usage_summary_dimension

        out["group_by"] = (
            capo_appmonetization.types.usage_summary_dimension.deserialize_json(
                data["groupBy"]
            )
        )
    if data.get("filterBy") is not None:
        import capo_appmonetization.types.usage_summary_filter_by

        out["filter_by"] = (
            capo_appmonetization.types.usage_summary_filter_by.deserialize_json(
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
