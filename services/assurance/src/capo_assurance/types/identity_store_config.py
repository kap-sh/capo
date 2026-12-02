"""Generated from Smithy shape ``com.amazonaws.assurance#IdentityStoreConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.iam_role_arn
    import capo_assurance.types.identity_center_instance_arn


class IdentityStoreConfig(TypedDict, closed=True):
    instance_arn: (
        "capo_assurance.types.identity_center_instance_arn.IdentityCenterInstanceArn"
    )
    """<p>The ARN of your IAM Identity Center instance.</p>"""
    identity_center_role: "capo_assurance.types.iam_role_arn.IamRoleArn"
    """<p>The IAM role assumed through Trusted Identity Propagation to issue temporary credentials for IAM Identity Center users. Trust policy must allow the AWS Assurance service principal to sts:AssumeRole and sts:SetContext.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: IdentityStoreConfig) -> dict:
    out: dict = {}
    out["instanceArn"] = value["instance_arn"]
    out["identityCenterRole"] = value["identity_center_role"]
    return out


def deserialize_cbor(data: dict) -> IdentityStoreConfig:
    out: IdentityStoreConfig = {}  # type: ignore[typeddict-item]
    if data.get("instanceArn") is not None:
        out["instance_arn"] = data["instanceArn"]
    else:
        out["instance_arn"] = ""
    if data.get("identityCenterRole") is not None:
        out["identity_center_role"] = data["identityCenterRole"]
    else:
        out["identity_center_role"] = ""
    return out
