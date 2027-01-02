"""Generated from Smithy shape ``com.amazonaws.ec2#GetHostReservationPurchasePreviewRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.offering_id
    import capo_ec2.types.request_host_id_set


class GetHostReservationPurchasePreviewRequest(TypedDict, closed=True):
    host_id_set: NotRequired["capo_ec2.types.request_host_id_set.RequestHostIdSet"]
    """<p>The IDs of the Dedicated Hosts with which the reservation is associated.</p>"""
    offering_id: NotRequired["capo_ec2.types.offering_id.OfferingId"]
    """<p>The offering ID of the reservation.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: GetHostReservationPurchasePreviewRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "host_id_set" in value:
        import capo_ec2.types.request_host_id_set

        capo_ec2.types.request_host_id_set._serialize_ec2_query(
            value["host_id_set"], pairs, f"{key_prefix}HostIdSet"
        )
    if "offering_id" in value:
        pairs.append((f"{key_prefix}OfferingId", str(value["offering_id"])))
