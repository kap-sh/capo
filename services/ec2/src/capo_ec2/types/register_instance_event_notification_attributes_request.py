"""Generated from Smithy shape ``com.amazonaws.ec2#RegisterInstanceEventNotificationAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.register_instance_tag_attribute_request


class RegisterInstanceEventNotificationAttributesRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    instance_tag_attribute: NotRequired[
        "capo_ec2.types.register_instance_tag_attribute_request.RegisterInstanceTagAttributeRequest"
    ]
    """<p>Information about the tag keys to register.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RegisterInstanceEventNotificationAttributesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "instance_tag_attribute" in value:
        import capo_ec2.types.register_instance_tag_attribute_request

        capo_ec2.types.register_instance_tag_attribute_request._serialize_ec2_query(
            value["instance_tag_attribute"], pairs, f"{key_prefix}InstanceTagAttribute"
        )
