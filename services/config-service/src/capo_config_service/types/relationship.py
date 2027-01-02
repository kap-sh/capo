"""Generated from Smithy shape ``com.amazonaws.configservice#Relationship``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.relationship_name
    import capo_config_service.types.resource_id
    import capo_config_service.types.resource_name
    import capo_config_service.types.resource_type


class Relationship(TypedDict, closed=True):
    resource_type: NotRequired["capo_config_service.types.resource_type.ResourceType"]
    """<p>The resource type of the related resource.</p>"""
    resource_id: NotRequired["capo_config_service.types.resource_id.ResourceId"]
    """<p>The ID of the related resource (for example, <code>sg-xxxxxx</code>).</p>"""
    resource_name: NotRequired["capo_config_service.types.resource_name.ResourceName"]
    """<p>The custom name of the related resource, if available.</p>"""
    relationship_name: NotRequired[
        "capo_config_service.types.relationship_name.RelationshipName"
    ]
    """<p>The type of relationship with the related resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Relationship:
    out: Relationship = {}  # type: ignore[typeddict-item]
    if data.get("resourceType") is not None:
        import capo_config_service.types.resource_type

        out["resource_type"] = (
            capo_config_service.types.resource_type._deserialize_aws_json_1_1(
                data["resourceType"]
            )
        )
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceName") is not None:
        out["resource_name"] = data["resourceName"]
    if data.get("relationshipName") is not None:
        out["relationship_name"] = data["relationshipName"]
    return out
