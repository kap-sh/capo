"""Generated from Smithy shape ``com.amazonaws.odb#DisassociateIamRoleFromResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_odb.types.arn
    import capo_odb.types.role_arn
    import capo_odb.types.supported_aws_integration


class DisassociateIamRoleFromResourceInput(TypedDict, closed=True):
    iam_role_arn: "capo_odb.types.role_arn.RoleArn"
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) service role to disassociate from the resource.</p>"""
    aws_integration: "capo_odb.types.supported_aws_integration.SupportedAwsIntegration"
    """<p>The Amazon Web Services integration configuration settings for the Amazon Web Services Identity and Access Management (IAM) service role disassociation.</p>"""
    resource_arn: "capo_odb.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the target resource to disassociate from the Amazon Web Services Identity and Access Management (IAM) service role.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DisassociateIamRoleFromResourceInput) -> dict:
    out: dict = {}
    out["iamRoleArn"] = value["iam_role_arn"]
    import capo_odb.types.supported_aws_integration

    out["awsIntegration"] = (
        capo_odb.types.supported_aws_integration._serialize_aws_json_1_0(
            value["aws_integration"]
        )
    )
    out["resourceArn"] = value["resource_arn"]
    return out
