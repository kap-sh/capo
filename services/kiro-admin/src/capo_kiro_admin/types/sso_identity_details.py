"""Generated from Smithy shape ``com.amazonaws.kiroadmin#SSOIdentityDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.sso_instance_arn
    import capo_kiro_admin.types.sso_region


class SSOIdentityDetails(TypedDict, closed=True):
    instance_arn: "capo_kiro_admin.types.sso_instance_arn.SSOInstanceArn"
    """The Amazon Resource Name (ARN) of the IAM Identity Center instance."""
    sso_region: NotRequired["capo_kiro_admin.types.sso_region.SSORegion"]
    """The AWS Region of the IAM Identity Center instance."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SSOIdentityDetails:
    out: SSOIdentityDetails = {}  # type: ignore[typeddict-item]
    if data.get("instanceArn") is not None:
        out["instance_arn"] = data["instanceArn"]
    else:
        out["instance_arn"] = ""
    if data.get("ssoRegion") is not None:
        out["sso_region"] = data["ssoRegion"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SSOIdentityDetails:
    out: SSOIdentityDetails = {}  # type: ignore[typeddict-item]
    if data.get("instanceArn") is not None:
        out["instance_arn"] = data["instanceArn"]
    else:
        out["instance_arn"] = ""
    if data.get("ssoRegion") is not None:
        out["sso_region"] = data["ssoRegion"]
    return out
