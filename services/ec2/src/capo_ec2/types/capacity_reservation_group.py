"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class CapacityReservationGroup(TypedDict, closed=True):
    group_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of the resource group.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the resource group.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityReservationGroup:
    out: CapacityReservationGroup = {}  # type: ignore[typeddict-item]
    child_group_arn = el.find("groupArn")
    if child_group_arn is not None:
        out["group_arn"] = str(child_group_arn.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    return out
