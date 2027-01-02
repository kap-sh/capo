"""Generated from Smithy shape ``com.amazonaws.shield#ProtectionLimits``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_shield.types.limits


class ProtectionLimits(TypedDict, closed=True):
    protected_resource_type_limits: "capo_shield.types.limits.Limits"
    """<p>The maximum number of resource types that you can specify in a protection.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProtectionLimits:
    out: ProtectionLimits = {}  # type: ignore[typeddict-item]
    if data.get("ProtectedResourceTypeLimits") is not None:
        import capo_shield.types.limits

        out["protected_resource_type_limits"] = (
            capo_shield.types.limits._deserialize_aws_json_1_1(
                data["ProtectedResourceTypeLimits"]
            )
        )
    else:
        out["protected_resource_type_limits"] = []
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ProtectionLimits:
    out: ProtectionLimits = {}  # type: ignore[typeddict-item]
    if data.get("ProtectedResourceTypeLimits") is not None:
        import capo_shield.types.limits

        out["protected_resource_type_limits"] = (
            capo_shield.types.limits._deserialize_cbor(
                data["ProtectedResourceTypeLimits"]
            )
        )
    else:
        out["protected_resource_type_limits"] = []
    return out
