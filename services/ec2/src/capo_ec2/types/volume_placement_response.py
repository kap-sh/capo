"""Generated from Smithy shape ``com.amazonaws.ec2#VolumePlacementResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.placement_group_id


class VolumePlacementResponse(TypedDict, closed=True):
    group_id: NotRequired["capo_ec2.types.placement_group_id.PlacementGroupId"]
    """<p>Reserved for future use.</p>"""
    partition_number: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>Reserved for future use.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VolumePlacementResponse, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "group_id" in value:
        pairs.append((f"{key_prefix}GroupId", str(value["group_id"])))
    if "partition_number" in value:
        pairs.append((f"{key_prefix}PartitionNumber", str(value["partition_number"])))


def deserialize_ec2_query(el: Element) -> VolumePlacementResponse:
    out: VolumePlacementResponse = {}  # type: ignore[typeddict-item]
    child_group_id = el.find("groupId")
    if child_group_id is not None:
        out["group_id"] = str(child_group_id.text or "")
    child_partition_number = el.find("partitionNumber")
    if child_partition_number is not None:
        out["partition_number"] = int(child_partition_number.text or "")
    return out
