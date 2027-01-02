"""Generated from Smithy shape ``com.amazonaws.autoscaling#Tag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.propagate_at_launch
    import capo_auto_scaling.types.tag_key
    import capo_auto_scaling.types.tag_value
    import capo_auto_scaling.types.xml_string


class Tag(TypedDict, closed=True):
    resource_id: NotRequired["capo_auto_scaling.types.xml_string.XmlString"]
    """<p>The name of the Auto Scaling group.</p>"""
    resource_type: NotRequired["capo_auto_scaling.types.xml_string.XmlString"]
    """<p>The type of resource. The only supported value is <code>auto-scaling-group</code>.</p>"""
    key: NotRequired["capo_auto_scaling.types.tag_key.TagKey"]
    """<p>The tag key.</p>"""
    value: NotRequired["capo_auto_scaling.types.tag_value.TagValue"]
    """<p>The tag value.</p>"""
    propagate_at_launch: NotRequired[
        "capo_auto_scaling.types.propagate_at_launch.PropagateAtLaunch"
    ]
    """<p>Determines whether the tag is added to new instances as they are launched in the group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(value: Tag, pairs: list[tuple[str, str]], prefix: str) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_id" in value:
        pairs.append((f"{key_prefix}ResourceId", str(value["resource_id"])))
    if "resource_type" in value:
        pairs.append((f"{key_prefix}ResourceType", str(value["resource_type"])))
    if "key" in value:
        pairs.append((f"{key_prefix}Key", str(value["key"])))
    if "value" in value:
        pairs.append((f"{key_prefix}Value", str(value["value"])))
    if "propagate_at_launch" in value:
        pairs.append(
            (
                f"{key_prefix}PropagateAtLaunch",
                "true" if value["propagate_at_launch"] else "false",
            )
        )
