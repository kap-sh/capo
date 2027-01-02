"""Generated from Smithy shape ``com.amazonaws.ec2#TagSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.resource_type
    import capo_ec2.types.tag_list


class TagSpecification(TypedDict, closed=True):
    resource_type: NotRequired["capo_ec2.types.resource_type.ResourceType"]
    """<p>The type of resource to tag on creation.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags to apply to the resource.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TagSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_type" in value:
        import capo_ec2.types.resource_type

        capo_ec2.types.resource_type._serialize_ec2_query(
            value["resource_type"], pairs, f"{key_prefix}ResourceType"
        )
    if "tags" in value:
        import capo_ec2.types.tag_list

        capo_ec2.types.tag_list._serialize_ec2_query(
            value["tags"], pairs, f"{key_prefix}Tag"
        )


def _deserialize_ec2_query(el: Element) -> TagSpecification:
    out: TagSpecification = {}  # type: ignore[typeddict-item]
    child_resource_type = el.find("resourceType")
    if child_resource_type is not None:
        import capo_ec2.types.resource_type

        out["resource_type"] = capo_ec2.types.resource_type._deserialize_ec2_query(
            child_resource_type
        )
    child_tags = el.find("Tag")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
