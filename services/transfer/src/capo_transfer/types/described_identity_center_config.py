"""Generated from Smithy shape ``com.amazonaws.transfer#DescribedIdentityCenterConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.identity_center_application_arn
    import capo_transfer.types.identity_center_instance_arn
    import capo_transfer.types.role


class DescribedIdentityCenterConfig(TypedDict, closed=True):
    application_arn: NotRequired[
        "capo_transfer.types.identity_center_application_arn.IdentityCenterApplicationArn"
    ]
    """<p>The Amazon Resource Name (ARN) for the IAM Identity Center application: this value is set automatically when you create your web app.</p>"""
    instance_arn: NotRequired[
        "capo_transfer.types.identity_center_instance_arn.IdentityCenterInstanceArn"
    ]
    """<p>The Amazon Resource Name (ARN) for the IAM Identity Center used for the web app.</p>"""
    role: NotRequired["capo_transfer.types.role.Role"]
    """<p>The IAM role in IAM Identity Center used for the web app.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribedIdentityCenterConfig:
    out: DescribedIdentityCenterConfig = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationArn") is not None:
        out["application_arn"] = data["ApplicationArn"]
    if data.get("InstanceArn") is not None:
        out["instance_arn"] = data["InstanceArn"]
    if data.get("Role") is not None:
        out["role"] = data["Role"]
    return out
