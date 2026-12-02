"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetAppSubscriptionSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.count
    import capo_appmonetization.types.subscription_group_list
    import capo_appmonetization.types.subscription_summary_dimension
    import capo_appmonetization.types.timestamp


class GetAppSubscriptionSummaryResponse(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    group_by: "capo_appmonetization.types.subscription_summary_dimension.SubscriptionSummaryDimension"
    """The dimension that the summary is grouped by."""
    total_subscribers: "capo_appmonetization.types.count.Count"
    """The total number of subscribers across the app."""
    groups: "capo_appmonetization.types.subscription_group_list.SubscriptionGroupList"
    """One row per value of the groupBy dimension (subscriber count per status or per plan)."""
    updated_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time the summary was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: GetAppSubscriptionSummaryResponse) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    import capo_appmonetization.types.subscription_summary_dimension

    out["groupBy"] = (
        capo_appmonetization.types.subscription_summary_dimension.serialize_json(
            value["group_by"]
        )
    )
    out["totalSubscribers"] = value["total_subscribers"]
    import capo_appmonetization.types.subscription_group_list

    out["groups"] = capo_appmonetization.types.subscription_group_list.serialize_json(
        value["groups"]
    )
    import capo_appmonetization.types.timestamp

    out["updatedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> GetAppSubscriptionSummaryResponse:
    out: GetAppSubscriptionSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("groupBy") is not None:
        import capo_appmonetization.types.subscription_summary_dimension

        out["group_by"] = (
            capo_appmonetization.types.subscription_summary_dimension.deserialize_json(
                data["groupBy"]
            )
        )
    else:
        import typing

        out["group_by"] = typing.cast(
            "capo_appmonetization.types.subscription_summary_dimension.SubscriptionSummaryDimension",
            "",
        )
    if data.get("totalSubscribers") is not None:
        out["total_subscribers"] = data["totalSubscribers"]
    else:
        out["total_subscribers"] = 0
    if data.get("groups") is not None:
        import capo_appmonetization.types.subscription_group_list

        out["groups"] = (
            capo_appmonetization.types.subscription_group_list.deserialize_json(
                data["groups"]
            )
        )
    else:
        out["groups"] = []
    if data.get("updatedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["updated_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
