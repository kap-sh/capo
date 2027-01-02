"""Generated from Smithy shape ``com.amazonaws.kiroadmin#CreditPool``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.resource_arn


class CreditPool(TypedDict, closed=True):
    arn: "capo_kiro_admin.types.resource_arn.ResourceArn"
    """The Amazon Resource Name (ARN) of the credit pool."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreditPool:
    out: CreditPool = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreditPool:
    out: CreditPool = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out
