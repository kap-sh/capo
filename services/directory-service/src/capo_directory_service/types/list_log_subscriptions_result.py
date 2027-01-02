"""Generated from Smithy shape ``com.amazonaws.directoryservice#ListLogSubscriptionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.log_subscriptions
    import capo_directory_service.types.next_token


class ListLogSubscriptionsResult(TypedDict, closed=True):
    log_subscriptions: NotRequired[
        "capo_directory_service.types.log_subscriptions.LogSubscriptions"
    ]
    """<p>A list of active <a>LogSubscription</a> objects for calling the Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_directory_service.types.next_token.NextToken"]
    """<p>The token for the next set of items to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLogSubscriptionsResult:
    out: ListLogSubscriptionsResult = {}  # type: ignore[typeddict-item]
    if data.get("LogSubscriptions") is not None:
        import capo_directory_service.types.log_subscriptions

        out["log_subscriptions"] = (
            capo_directory_service.types.log_subscriptions._deserialize_aws_json_1_1(
                data["LogSubscriptions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListLogSubscriptionsResult:
    out: ListLogSubscriptionsResult = {}  # type: ignore[typeddict-item]
    if data.get("LogSubscriptions") is not None:
        import capo_directory_service.types.log_subscriptions

        out["log_subscriptions"] = (
            capo_directory_service.types.log_subscriptions._deserialize_cbor(
                data["LogSubscriptions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
