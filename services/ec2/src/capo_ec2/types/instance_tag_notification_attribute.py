"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceTagNotificationAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_tag_key_set


class InstanceTagNotificationAttribute(TypedDict, closed=True):
    instance_tag_keys: NotRequired[
        "capo_ec2.types.instance_tag_key_set.InstanceTagKeySet"
    ]
    """<p>The registered tag keys.</p>"""
    include_all_tags_of_instance: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates wheter all tag keys in the current Region are registered to appear in scheduled event notifications. <code>true</code> indicates that all tag keys in the current Region are registered.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceTagNotificationAttribute:
    out: InstanceTagNotificationAttribute = {}  # type: ignore[typeddict-item]
    child_instance_tag_keys = el.find("instanceTagKeySet")
    if child_instance_tag_keys is not None:
        import capo_ec2.types.instance_tag_key_set

        out["instance_tag_keys"] = (
            capo_ec2.types.instance_tag_key_set._deserialize_ec2_query(
                child_instance_tag_keys
            )
        )
    child_include_all_tags_of_instance = el.find("includeAllTagsOfInstance")
    if child_include_all_tags_of_instance is not None:
        out["include_all_tags_of_instance"] = (
            child_include_all_tags_of_instance.text or ""
        ).lower() == "true"
    return out
