"""Generated from Smithy shape ``com.amazonaws.resourcegroups#ResourceIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.resource_arn
    import capo_resource_groups.types.resource_type


class ResourceIdentifier(TypedDict, closed=True):
    resource_arn: NotRequired["capo_resource_groups.types.resource_arn.ResourceArn"]
    """<p>The Amazon resource name (ARN) of a resource.</p>"""
    resource_type: NotRequired["capo_resource_groups.types.resource_type.ResourceType"]
    """<p>The resource type of a resource, such as <code>AWS::EC2::Instance</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceIdentifier:
    out: ResourceIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    return out
