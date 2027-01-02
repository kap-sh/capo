"""Generated from Smithy shape ``com.amazonaws.kiroadmin#SSOIdentitySource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.sso_instance_arn
    import capo_kiro_admin.types.sso_region


class SSOIdentitySource(TypedDict, closed=True):
    instance_arn: "capo_kiro_admin.types.sso_instance_arn.SSOInstanceArn"
    """The Amazon Resource Name (ARN) of the IAM Identity Center instance."""
    sso_region: NotRequired["capo_kiro_admin.types.sso_region.SSORegion"]
    """The AWS Region of the IAM Identity Center instance. Required when you create a profile."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SSOIdentitySource) -> dict:
    out: dict = {}
    out["instanceArn"] = value["instance_arn"]
    if "sso_region" in value:
        out["ssoRegion"] = value["sso_region"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SSOIdentitySource) -> dict:
    out: dict = {}
    out["instanceArn"] = value["instance_arn"]
    if "sso_region" in value:
        out["ssoRegion"] = value["sso_region"]
    return out
