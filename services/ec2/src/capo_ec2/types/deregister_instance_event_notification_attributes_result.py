"""Generated from Smithy shape ``com.amazonaws.ec2#DeregisterInstanceEventNotificationAttributesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_tag_notification_attribute


class DeregisterInstanceEventNotificationAttributesResult(TypedDict, closed=True):
    instance_tag_attribute: NotRequired[
        "capo_ec2.types.instance_tag_notification_attribute.InstanceTagNotificationAttribute"
    ]
    """<p>The resulting set of tag keys.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DeregisterInstanceEventNotificationAttributesResult:
    out: DeregisterInstanceEventNotificationAttributesResult = {}  # type: ignore[typeddict-item]
    child_instance_tag_attribute = el.find("instanceTagAttribute")
    if child_instance_tag_attribute is not None:
        import capo_ec2.types.instance_tag_notification_attribute

        out["instance_tag_attribute"] = (
            capo_ec2.types.instance_tag_notification_attribute._deserialize_ec2_query(
                child_instance_tag_attribute
            )
        )
    return out
