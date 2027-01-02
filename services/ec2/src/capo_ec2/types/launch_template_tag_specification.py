"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateTagSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.resource_type
    import capo_ec2.types.tag_list


class LaunchTemplateTagSpecification(TypedDict, closed=True):
    resource_type: NotRequired["capo_ec2.types.resource_type.ResourceType"]
    """<p>The type of resource to tag.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags for the resource.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LaunchTemplateTagSpecification:
    out: LaunchTemplateTagSpecification = {}  # type: ignore[typeddict-item]
    child_resource_type = el.find("resourceType")
    if child_resource_type is not None:
        import capo_ec2.types.resource_type

        out["resource_type"] = capo_ec2.types.resource_type._deserialize_ec2_query(
            child_resource_type
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
