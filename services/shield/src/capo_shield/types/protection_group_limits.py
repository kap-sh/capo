"""Generated from Smithy shape ``com.amazonaws.shield#ProtectionGroupLimits``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_shield.errors import DeserializationError

if TYPE_CHECKING:
    import capo_shield.types.long
    import capo_shield.types.protection_group_pattern_type_limits


class ProtectionGroupLimits(TypedDict, closed=True):
    max_protection_groups: "capo_shield.types.long.Long"
    """<p>The maximum number of protection groups that you can have at one time. </p>"""
    pattern_type_limits: "capo_shield.types.protection_group_pattern_type_limits.ProtectionGroupPatternTypeLimits"
    """<p>Limits settings by pattern type in the protection groups for your subscription. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProtectionGroupLimits:
    out: ProtectionGroupLimits = {}  # type: ignore[typeddict-item]
    if data.get("MaxProtectionGroups") is not None:
        out["max_protection_groups"] = data["MaxProtectionGroups"]
    else:
        out["max_protection_groups"] = 0
    if data.get("PatternTypeLimits") is not None:
        import capo_shield.types.protection_group_pattern_type_limits

        out["pattern_type_limits"] = (
            capo_shield.types.protection_group_pattern_type_limits._deserialize_aws_json_1_1(
                data["PatternTypeLimits"]
            )
        )
    else:
        raise DeserializationError("ProtectionGroupLimits.pattern_type_limits required")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ProtectionGroupLimits:
    out: ProtectionGroupLimits = {}  # type: ignore[typeddict-item]
    if data.get("MaxProtectionGroups") is not None:
        out["max_protection_groups"] = data["MaxProtectionGroups"]
    else:
        out["max_protection_groups"] = 0
    if data.get("PatternTypeLimits") is not None:
        import capo_shield.types.protection_group_pattern_type_limits

        out["pattern_type_limits"] = (
            capo_shield.types.protection_group_pattern_type_limits._deserialize_cbor(
                data["PatternTypeLimits"]
            )
        )
    else:
        raise DeserializationError("ProtectionGroupLimits.pattern_type_limits required")
    return out
