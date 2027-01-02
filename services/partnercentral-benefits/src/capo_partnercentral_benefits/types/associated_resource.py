"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#AssociatedResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.arn
    import capo_partnercentral_benefits.types.resource_type


class AssociatedResource(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_partnercentral_benefits.types.resource_type.ResourceType"
    ]
    """<p>The type of AWS resource (e.g., EC2 instance, S3 bucket, Lambda function).</p>"""
    resource_identifier: NotRequired["str"]
    """<p>The unique identifier of the AWS resource within its service.</p>"""
    resource_arn: NotRequired["capo_partnercentral_benefits.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the AWS resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AssociatedResource) -> dict:
    out: dict = {}
    if "resource_type" in value:
        import capo_partnercentral_benefits.types.resource_type

        out["ResourceType"] = (
            capo_partnercentral_benefits.types.resource_type._serialize_aws_json_1_0(
                value["resource_type"]
            )
        )
    if "resource_identifier" in value:
        out["ResourceIdentifier"] = value["resource_identifier"]
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    return out
