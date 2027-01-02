"""Generated from Smithy shape ``com.amazonaws.ec2#DeregisterInstanceTagAttributeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_tag_key_set


class DeregisterInstanceTagAttributeRequest(TypedDict, closed=True):
    include_all_tags_of_instance: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to deregister all tag keys in the current Region. Specify <code>false</code> to deregister all tag keys.</p>"""
    instance_tag_keys: NotRequired[
        "capo_ec2.types.instance_tag_key_set.InstanceTagKeySet"
    ]
    """<p>Information about the tag keys to deregister.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeregisterInstanceTagAttributeRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "include_all_tags_of_instance" in value:
        pairs.append(
            (
                f"{key_prefix}IncludeAllTagsOfInstance",
                "true" if value["include_all_tags_of_instance"] else "false",
            )
        )
    if "instance_tag_keys" in value:
        import capo_ec2.types.instance_tag_key_set

        capo_ec2.types.instance_tag_key_set._serialize_ec2_query(
            value["instance_tag_keys"], pairs, f"{key_prefix}InstanceTagKey"
        )
