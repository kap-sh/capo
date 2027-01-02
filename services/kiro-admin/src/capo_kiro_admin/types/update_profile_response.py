"""Generated from Smithy shape ``com.amazonaws.kiroadmin#UpdateProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.profile_arn


class UpdateProfileResponse(TypedDict, closed=True):
    profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn"
    """The Amazon Resource Name (ARN) of the profile."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateProfileResponse:
    out: UpdateProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("profileArn") is not None:
        out["profile_arn"] = data["profileArn"]
    else:
        out["profile_arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateProfileResponse:
    out: UpdateProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("profileArn") is not None:
        out["profile_arn"] = data["profileArn"]
    else:
        out["profile_arn"] = ""
    return out
