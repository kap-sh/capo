"""Generated from Smithy shape ``com.amazonaws.ec2#ReplaceImageInstanceTypeSpecificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.image_id
    import capo_ec2.types.instance_type_specification_request


class ReplaceImageInstanceTypeSpecificationRequest(TypedDict, closed=True):
    image_id: NotRequired["capo_ec2.types.image_id.ImageId"]
    """<p>The ID of the AMI.</p>"""
    instance_type_specification: NotRequired[
        "capo_ec2.types.instance_type_specification_request.InstanceTypeSpecificationRequest"
    ]
    """<p>The instance type specification to set on the AMI. Omit this parameter to remove the existing instance type specification.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReplaceImageInstanceTypeSpecificationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "image_id" in value:
        pairs.append((f"{key_prefix}ImageId", str(value["image_id"])))
    if "instance_type_specification" in value:
        import capo_ec2.types.instance_type_specification_request

        capo_ec2.types.instance_type_specification_request._serialize_ec2_query(
            value["instance_type_specification"],
            pairs,
            f"{key_prefix}InstanceTypeSpecification",
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
