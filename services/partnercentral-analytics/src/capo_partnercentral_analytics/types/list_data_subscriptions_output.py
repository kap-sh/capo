"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#ListDataSubscriptionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.data_subscription_summary_list
    import capo_partnercentral_analytics.types.next_token


class ListDataSubscriptionsOutput(TypedDict, closed=True):
    data_subscriptions: "capo_partnercentral_analytics.types.data_subscription_summary_list.DataSubscriptionSummaryList"
    """The data subscriptions owned by the caller, as summaries. Empty when the caller has no subscriptions. Call GetDataSubscription for the full detail of an entry."""
    next_token: NotRequired["capo_partnercentral_analytics.types.next_token.NextToken"]
    """Opaque pagination token to fetch the next page. Absent when no more results exist."""


# --- restJson1 ser/de ---
def serialize_json(value: ListDataSubscriptionsOutput) -> dict:
    out: dict = {}
    import capo_partnercentral_analytics.types.data_subscription_summary_list

    out["dataSubscriptions"] = (
        capo_partnercentral_analytics.types.data_subscription_summary_list.serialize_json(
            value["data_subscriptions"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListDataSubscriptionsOutput:
    out: ListDataSubscriptionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("dataSubscriptions") is not None:
        import capo_partnercentral_analytics.types.data_subscription_summary_list

        out["data_subscriptions"] = (
            capo_partnercentral_analytics.types.data_subscription_summary_list.deserialize_json(
                data["dataSubscriptions"]
            )
        )
    else:
        out["data_subscriptions"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
