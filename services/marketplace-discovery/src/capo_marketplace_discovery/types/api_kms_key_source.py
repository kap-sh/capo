"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiKmsKeySource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.iam_role_arn
    import capo_marketplace_discovery.types.kms_alias_arn


class ApiKmsKeySource(TypedDict, closed=True):
    alias_arn: "capo_marketplace_discovery.types.kms_alias_arn.KmsAliasArn"
    """<p>The ARN of the AWS KMS alias that identifies the seller's signing key.</p>"""
    role_arn: "capo_marketplace_discovery.types.iam_role_arn.IamRoleArn"
    """<p>The ARN of the IAM role in the seller's AWS account.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiKmsKeySource) -> dict:
    out: dict = {}
    out["aliasArn"] = value["alias_arn"]
    out["roleArn"] = value["role_arn"]
    return out


def deserialize_json(data: dict) -> ApiKmsKeySource:
    out: ApiKmsKeySource = {}  # type: ignore[typeddict-item]
    if data.get("aliasArn") is not None:
        out["alias_arn"] = data["aliasArn"]
    else:
        out["alias_arn"] = ""
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    else:
        out["role_arn"] = ""
    return out
