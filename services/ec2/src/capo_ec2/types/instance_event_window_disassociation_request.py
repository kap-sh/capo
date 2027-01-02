"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceEventWindowDisassociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.dedicated_host_id_list
    import capo_ec2.types.instance_id_list
    import capo_ec2.types.tag_list


class InstanceEventWindowDisassociationRequest(TypedDict, closed=True):
    instance_ids: NotRequired["capo_ec2.types.instance_id_list.InstanceIdList"]
    """<p>The IDs of the instances to disassociate from the event window.</p>"""
    instance_tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The instance tags to disassociate from the event window. Any instances associated with the tags will be disassociated from the event window.</p>"""
    dedicated_host_ids: NotRequired[
        "capo_ec2.types.dedicated_host_id_list.DedicatedHostIdList"
    ]
    """<p>The IDs of the Dedicated Hosts to disassociate from the event window.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: InstanceEventWindowDisassociationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "instance_ids" in value:
        import capo_ec2.types.instance_id_list

        capo_ec2.types.instance_id_list._serialize_ec2_query(
            value["instance_ids"], pairs, f"{key_prefix}InstanceId"
        )
    if "instance_tags" in value:
        import capo_ec2.types.tag_list

        capo_ec2.types.tag_list._serialize_ec2_query(
            value["instance_tags"], pairs, f"{key_prefix}InstanceTag"
        )
    if "dedicated_host_ids" in value:
        import capo_ec2.types.dedicated_host_id_list

        capo_ec2.types.dedicated_host_id_list._serialize_ec2_query(
            value["dedicated_host_ids"], pairs, f"{key_prefix}DedicatedHostId"
        )
