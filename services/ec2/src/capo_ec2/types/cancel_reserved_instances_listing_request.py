"""Generated from Smithy shape ``com.amazonaws.ec2#CancelReservedInstancesListingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.reserved_instances_listing_id


class CancelReservedInstancesListingRequest(TypedDict, closed=True):
    reserved_instances_listing_id: NotRequired[
        "capo_ec2.types.reserved_instances_listing_id.ReservedInstancesListingId"
    ]
    """<p>The ID of the Reserved Instance listing.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CancelReservedInstancesListingRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "reserved_instances_listing_id" in value:
        pairs.append(
            (
                f"{key_prefix}ReservedInstancesListingId",
                str(value["reserved_instances_listing_id"]),
            )
        )
