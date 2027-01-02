"""Generated from Smithy shape ``com.amazonaws.mailmanager#AddonSubscriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.addon_subscription

AddonSubscriptions: TypeAlias = list[
    "capo_mailmanager.types.addon_subscription.AddonSubscription"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AddonSubscriptions:
    import capo_mailmanager.types.addon_subscription

    out: AddonSubscriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mailmanager.types.addon_subscription._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AddonSubscriptions:
    import capo_mailmanager.types.addon_subscription

    out: AddonSubscriptions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.addon_subscription._deserialize_cbor(item))
    return out
