"""Generated from Smithy shape ``com.amazonaws.marketplacemetering#RegisterUsageResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_metering.types.non_empty_string
    import capo_marketplace_metering.types.timestamp


class RegisterUsageResult(TypedDict, closed=True):
    public_key_rotation_timestamp: NotRequired[
        "capo_marketplace_metering.types.timestamp.Timestamp"
    ]
    """<p>(Optional) Only included when public key version has expired</p>"""
    signature: NotRequired[
        "capo_marketplace_metering.types.non_empty_string.NonEmptyString"
    ]
    """<p>JWT Token</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegisterUsageResult:
    out: RegisterUsageResult = {}  # type: ignore[typeddict-item]
    if data.get("PublicKeyRotationTimestamp") is not None:
        import capo_marketplace_metering.types.timestamp

        out["public_key_rotation_timestamp"] = (
            capo_marketplace_metering.types.timestamp._deserialize_aws_json_1_1(
                data["PublicKeyRotationTimestamp"]
            )
        )
    if data.get("Signature") is not None:
        out["signature"] = data["Signature"]
    return out
