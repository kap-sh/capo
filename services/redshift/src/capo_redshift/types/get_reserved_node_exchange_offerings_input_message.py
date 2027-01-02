"""Generated from Smithy shape ``com.amazonaws.redshift#GetReservedNodeExchangeOfferingsInputMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.integer_optional
    import capo_redshift.types.string


class GetReservedNodeExchangeOfferingsInputMessage(TypedDict, closed=True):
    reserved_node_id: NotRequired["capo_redshift.types.string.String"]
    """<p>A string representing the node identifier for the DC1 Reserved Node to be exchanged.</p>"""
    max_records: NotRequired["capo_redshift.types.integer_optional.IntegerOptional"]
    """<p>An integer setting the maximum number of ReservedNodeOfferings to retrieve.</p>"""
    marker: NotRequired["capo_redshift.types.string.String"]
    """<p>A value that indicates the starting point for the next set of ReservedNodeOfferings.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetReservedNodeExchangeOfferingsInputMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "reserved_node_id" in value:
        pairs.append((f"{key_prefix}ReservedNodeId", str(value["reserved_node_id"])))
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
