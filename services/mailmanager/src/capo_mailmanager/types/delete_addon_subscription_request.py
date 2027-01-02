"""Generated from Smithy shape ``com.amazonaws.mailmanager#DeleteAddonSubscriptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.addon_subscription_id


class DeleteAddonSubscriptionRequest(TypedDict, closed=True):
    addon_subscription_id: (
        "capo_mailmanager.types.addon_subscription_id.AddonSubscriptionId"
    )
    """<p>The Add On subscription ID to delete.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteAddonSubscriptionRequest) -> dict:
    out: dict = {}
    out["AddonSubscriptionId"] = value["addon_subscription_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteAddonSubscriptionRequest) -> dict:
    out: dict = {}
    out["AddonSubscriptionId"] = value["addon_subscription_id"]
    return out
