"""Generated from Smithy shape ``com.amazonaws.ec2#SubnetCidrReservation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.subnet_cidr_reservation_id
    import capo_ec2.types.subnet_cidr_reservation_type
    import capo_ec2.types.subnet_id
    import capo_ec2.types.tag_list


class SubnetCidrReservation(TypedDict, closed=True):
    subnet_cidr_reservation_id: NotRequired[
        "capo_ec2.types.subnet_cidr_reservation_id.SubnetCidrReservationId"
    ]
    """<p>The ID of the subnet CIDR reservation.</p>"""
    subnet_id: NotRequired["capo_ec2.types.subnet_id.SubnetId"]
    """<p>The ID of the subnet.</p>"""
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The CIDR that has been reserved.</p>"""
    reservation_type: NotRequired[
        "capo_ec2.types.subnet_cidr_reservation_type.SubnetCidrReservationType"
    ]
    """<p>The type of reservation. </p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the account that owns the subnet CIDR reservation. </p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description assigned to the subnet CIDR reservation.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the subnet CIDR reservation.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SubnetCidrReservation:
    out: SubnetCidrReservation = {}  # type: ignore[typeddict-item]
    child_subnet_cidr_reservation_id = el.find("subnetCidrReservationId")
    if child_subnet_cidr_reservation_id is not None:
        out["subnet_cidr_reservation_id"] = str(
            child_subnet_cidr_reservation_id.text or ""
        )
    child_subnet_id = el.find("subnetId")
    if child_subnet_id is not None:
        out["subnet_id"] = str(child_subnet_id.text or "")
    child_cidr = el.find("cidr")
    if child_cidr is not None:
        out["cidr"] = str(child_cidr.text or "")
    child_reservation_type = el.find("reservationType")
    if child_reservation_type is not None:
        import capo_ec2.types.subnet_cidr_reservation_type

        out["reservation_type"] = (
            capo_ec2.types.subnet_cidr_reservation_type._deserialize_ec2_query(
                child_reservation_type
            )
        )
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
