"""Generated from Smithy shape ``com.amazonaws.kiroadmin#DeleteProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.profile_arn


class DeleteProfileRequest(TypedDict, closed=True):
    profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn"
    """The Amazon Resource Name (ARN) of the profile to delete."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteProfileRequest) -> dict:
    out: dict = {}
    out["profileArn"] = value["profile_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteProfileRequest) -> dict:
    out: dict = {}
    out["profileArn"] = value["profile_arn"]
    return out
