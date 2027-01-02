"""Generated from Smithy shape ``com.amazonaws.mailmanager#AddonInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mailmanager.types.addon_instance_arn
    import capo_mailmanager.types.addon_instance_id
    import capo_mailmanager.types.addon_name
    import capo_mailmanager.types.addon_subscription_id


class AddonInstance(TypedDict, closed=True):
    addon_instance_id: NotRequired[
        "capo_mailmanager.types.addon_instance_id.AddonInstanceId"
    ]
    """<p>The unique ID of the Add On instance.</p>"""
    addon_subscription_id: NotRequired[
        "capo_mailmanager.types.addon_subscription_id.AddonSubscriptionId"
    ]
    """<p>The subscription ID for the instance.</p>"""
    addon_name: NotRequired["capo_mailmanager.types.addon_name.AddonName"]
    """<p>The name of the Add On for the instance.</p>"""
    addon_instance_arn: NotRequired[
        "capo_mailmanager.types.addon_instance_arn.AddonInstanceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Add On instance.</p>"""
    created_timestamp: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the Add On instance was created.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AddonInstance:
    out: AddonInstance = {}  # type: ignore[typeddict-item]
    if data.get("AddonInstanceId") is not None:
        out["addon_instance_id"] = data["AddonInstanceId"]
    if data.get("AddonSubscriptionId") is not None:
        out["addon_subscription_id"] = data["AddonSubscriptionId"]
    if data.get("AddonName") is not None:
        out["addon_name"] = data["AddonName"]
    if data.get("AddonInstanceArn") is not None:
        out["addon_instance_arn"] = data["AddonInstanceArn"]
    if data.get("CreatedTimestamp") is not None:
        import capo_mailmanager.types._prelude.timestamp

        out["created_timestamp"] = (
            capo_mailmanager.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["CreatedTimestamp"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AddonInstance:
    out: AddonInstance = {}  # type: ignore[typeddict-item]
    if data.get("AddonInstanceId") is not None:
        out["addon_instance_id"] = data["AddonInstanceId"]
    if data.get("AddonSubscriptionId") is not None:
        out["addon_subscription_id"] = data["AddonSubscriptionId"]
    if data.get("AddonName") is not None:
        out["addon_name"] = data["AddonName"]
    if data.get("AddonInstanceArn") is not None:
        out["addon_instance_arn"] = data["AddonInstanceArn"]
    if data.get("CreatedTimestamp") is not None:
        import capo_mailmanager.types._prelude.timestamp

        out["created_timestamp"] = (
            capo_mailmanager.types._prelude.timestamp._deserialize_cbor(
                data["CreatedTimestamp"]
            )
        )
    return out
