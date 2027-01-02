"""Generated from Smithy shape ``com.amazonaws.redshift#PurchaseReservedNodeOfferingMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.integer_optional
    import capo_redshift.types.string


class PurchaseReservedNodeOfferingMessage(TypedDict, closed=True):
    reserved_node_offering_id: NotRequired["capo_redshift.types.string.String"]
    """<p>The unique identifier of the reserved node offering you want to purchase.</p>"""
    node_count: NotRequired["capo_redshift.types.integer_optional.IntegerOptional"]
    """<p>The number of reserved nodes that you want to purchase.</p> <p>Default: <code>1</code> </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: PurchaseReservedNodeOfferingMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "reserved_node_offering_id" in value:
        pairs.append(
            (
                f"{key_prefix}ReservedNodeOfferingId",
                str(value["reserved_node_offering_id"]),
            )
        )
    if "node_count" in value:
        pairs.append((f"{key_prefix}NodeCount", str(value["node_count"])))
