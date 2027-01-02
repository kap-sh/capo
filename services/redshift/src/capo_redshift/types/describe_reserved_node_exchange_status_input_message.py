"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeReservedNodeExchangeStatusInputMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.integer_optional
    import capo_redshift.types.string


class DescribeReservedNodeExchangeStatusInputMessage(TypedDict, closed=True):
    reserved_node_id: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the source reserved node in a reserved-node exchange request.</p>"""
    reserved_node_exchange_request_id: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the reserved-node exchange request.</p>"""
    max_records: NotRequired["capo_redshift.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified <code>MaxRecords</code> value, a value is returned in a <code>Marker</code> field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.</p>"""
    marker: NotRequired["capo_redshift.types.string.String"]
    """<p>An optional pagination token provided by a previous <code>DescribeReservedNodeExchangeStatus</code> request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by the <code>MaxRecords</code> parameter. You can retrieve the next set of response records by providing the returned marker value in the <code>Marker</code> parameter and retrying the request.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeReservedNodeExchangeStatusInputMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "reserved_node_id" in value:
        pairs.append((f"{key_prefix}ReservedNodeId", str(value["reserved_node_id"])))
    if "reserved_node_exchange_request_id" in value:
        pairs.append(
            (
                f"{key_prefix}ReservedNodeExchangeRequestId",
                str(value["reserved_node_exchange_request_id"]),
            )
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
