"""Generated from Smithy shape ``com.amazonaws.shield#SubscriptionLimits``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_shield.errors import DeserializationError

if TYPE_CHECKING:
    import capo_shield.types.protection_group_limits
    import capo_shield.types.protection_limits


class SubscriptionLimits(TypedDict, closed=True):
    protection_limits: "capo_shield.types.protection_limits.ProtectionLimits"
    """<p>Limits settings on protections for your subscription. </p>"""
    protection_group_limits: (
        "capo_shield.types.protection_group_limits.ProtectionGroupLimits"
    )
    """<p>Limits settings on protection groups for your subscription. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SubscriptionLimits:
    out: SubscriptionLimits = {}  # type: ignore[typeddict-item]
    if data.get("ProtectionLimits") is not None:
        import capo_shield.types.protection_limits

        out["protection_limits"] = (
            capo_shield.types.protection_limits._deserialize_aws_json_1_1(
                data["ProtectionLimits"]
            )
        )
    else:
        raise DeserializationError("SubscriptionLimits.protection_limits required")
    if data.get("ProtectionGroupLimits") is not None:
        import capo_shield.types.protection_group_limits

        out["protection_group_limits"] = (
            capo_shield.types.protection_group_limits._deserialize_aws_json_1_1(
                data["ProtectionGroupLimits"]
            )
        )
    else:
        raise DeserializationError(
            "SubscriptionLimits.protection_group_limits required"
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SubscriptionLimits:
    out: SubscriptionLimits = {}  # type: ignore[typeddict-item]
    if data.get("ProtectionLimits") is not None:
        import capo_shield.types.protection_limits

        out["protection_limits"] = (
            capo_shield.types.protection_limits._deserialize_cbor(
                data["ProtectionLimits"]
            )
        )
    else:
        raise DeserializationError("SubscriptionLimits.protection_limits required")
    if data.get("ProtectionGroupLimits") is not None:
        import capo_shield.types.protection_group_limits

        out["protection_group_limits"] = (
            capo_shield.types.protection_group_limits._deserialize_cbor(
                data["ProtectionGroupLimits"]
            )
        )
    else:
        raise DeserializationError(
            "SubscriptionLimits.protection_group_limits required"
        )
    return out
