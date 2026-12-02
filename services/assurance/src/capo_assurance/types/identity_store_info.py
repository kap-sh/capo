"""Generated from Smithy shape ``com.amazonaws.assurance#IdentityStoreInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.aws_region
    import capo_assurance.types.iam_role_arn
    import capo_assurance.types.identity_center_instance_arn
    import capo_assurance.types.identity_store_application_arn


class IdentityStoreInfo(TypedDict, closed=True):
    application_arn: NotRequired[
        "capo_assurance.types.identity_store_application_arn.IdentityStoreApplicationArn"
    ]
    """<p>The IAM Identity Center application ARN—created and managed by AWS Assurance.</p>"""
    instance_arn: NotRequired[
        "capo_assurance.types.identity_center_instance_arn.IdentityCenterInstanceArn"
    ]
    """<p>The ARN of your IAM Identity Center instance, as provided at create or update time.</p>"""
    region: NotRequired["capo_assurance.types.aws_region.AwsRegion"]
    """<p>The AWS Region of the IAM Identity Center instance.</p>"""
    identity_center_role: NotRequired["capo_assurance.types.iam_role_arn.IamRoleArn"]
    """<p>The IAM role assumed through Trusted Identity Propagation to issue temporary credentials for IAM Identity Center users.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: IdentityStoreInfo) -> dict:
    out: dict = {}
    if "application_arn" in value:
        out["applicationArn"] = value["application_arn"]
    if "instance_arn" in value:
        out["instanceArn"] = value["instance_arn"]
    if "region" in value:
        out["region"] = value["region"]
    if "identity_center_role" in value:
        out["identityCenterRole"] = value["identity_center_role"]
    return out


def deserialize_cbor(data: dict) -> IdentityStoreInfo:
    out: IdentityStoreInfo = {}  # type: ignore[typeddict-item]
    if data.get("applicationArn") is not None:
        out["application_arn"] = data["applicationArn"]
    if data.get("instanceArn") is not None:
        out["instance_arn"] = data["instanceArn"]
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("identityCenterRole") is not None:
        out["identity_center_role"] = data["identityCenterRole"]
    return out
