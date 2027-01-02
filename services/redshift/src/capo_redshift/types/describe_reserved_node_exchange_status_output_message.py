"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeReservedNodeExchangeStatusOutputMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.reserved_node_exchange_status_list
    import capo_redshift.types.string


class DescribeReservedNodeExchangeStatusOutputMessage(TypedDict, closed=True):
    reserved_node_exchange_status_details: NotRequired[
        "capo_redshift.types.reserved_node_exchange_status_list.ReservedNodeExchangeStatusList"
    ]
    """<p>The details of the reserved-node exchange request, including the status, request time, source reserved-node identifier, and additional details.</p>"""
    marker: NotRequired["capo_redshift.types.string.String"]
    """<p>A pagination token provided by a previous <code>DescribeReservedNodeExchangeStatus</code> request.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeReservedNodeExchangeStatusOutputMessage:
    out: DescribeReservedNodeExchangeStatusOutputMessage = {}  # type: ignore[typeddict-item]
    child_reserved_node_exchange_status_details = el.find(
        "ReservedNodeExchangeStatusDetails"
    )
    if child_reserved_node_exchange_status_details is not None:
        import capo_redshift.types.reserved_node_exchange_status_list

        out["reserved_node_exchange_status_details"] = (
            capo_redshift.types.reserved_node_exchange_status_list._deserialize_query(
                child_reserved_node_exchange_status_details
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
