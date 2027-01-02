"""Generated from Smithy shape ``com.amazonaws.mailmanager#AddonSubscription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mailmanager.types.addon_name
    import capo_mailmanager.types.addon_subscription_arn
    import capo_mailmanager.types.addon_subscription_id


class AddonSubscription(TypedDict, closed=True):
    addon_subscription_id: NotRequired[
        "capo_mailmanager.types.addon_subscription_id.AddonSubscriptionId"
    ]
    """<p>The unique ID of the Add On subscription.</p>"""
    addon_name: NotRequired["capo_mailmanager.types.addon_name.AddonName"]
    """<p>The name of the Add On.</p>"""
    addon_subscription_arn: NotRequired[
        "capo_mailmanager.types.addon_subscription_arn.AddonSubscriptionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Add On subscription.</p>"""
    created_timestamp: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the Add On subscription was created.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AddonSubscription:
    out: AddonSubscription = {}  # type: ignore[typeddict-item]
    if data.get("AddonSubscriptionId") is not None:
        out["addon_subscription_id"] = data["AddonSubscriptionId"]
    if data.get("AddonName") is not None:
        out["addon_name"] = data["AddonName"]
    if data.get("AddonSubscriptionArn") is not None:
        out["addon_subscription_arn"] = data["AddonSubscriptionArn"]
    if data.get("CreatedTimestamp") is not None:
        import capo_mailmanager.types._prelude.timestamp

        out["created_timestamp"] = (
            capo_mailmanager.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["CreatedTimestamp"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AddonSubscription:
    out: AddonSubscription = {}  # type: ignore[typeddict-item]
    if data.get("AddonSubscriptionId") is not None:
        out["addon_subscription_id"] = data["AddonSubscriptionId"]
    if data.get("AddonName") is not None:
        out["addon_name"] = data["AddonName"]
    if data.get("AddonSubscriptionArn") is not None:
        out["addon_subscription_arn"] = data["AddonSubscriptionArn"]
    if data.get("CreatedTimestamp") is not None:
        import capo_mailmanager.types._prelude.timestamp

        out["created_timestamp"] = (
            capo_mailmanager.types._prelude.timestamp._deserialize_cbor(
                data["CreatedTimestamp"]
            )
        )
    return out
