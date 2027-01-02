"""Generated from Smithy shape ``com.amazonaws.route53#GetHostedZoneChangeBatchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.change_batch
    import capo_route_53.types.change_batch_summary


class GetHostedZoneChangeBatchResponse(TypedDict, closed=True):
    change_batch_summary: "capo_route_53.types.change_batch_summary.ChangeBatchSummary"
    """<p>A summary of the change batch, including who submitted it and when.</p>"""
    change_batch: "capo_route_53.types.change_batch.ChangeBatch"
    """<p>The changes in the change batch. Each resource record set is in the same form that <code>ListResourceRecordSets</code> returns. For example, the name is in lowercase and ends with a dot.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetHostedZoneChangeBatchResponse:
    out: GetHostedZoneChangeBatchResponse = {}  # type: ignore[typeddict-item]
    child_change_batch_summary = el.find("ChangeBatchSummary")
    if child_change_batch_summary is not None:
        import capo_route_53.types.change_batch_summary

        out["change_batch_summary"] = (
            capo_route_53.types.change_batch_summary._deserialize_xml(
                child_change_batch_summary
            )
        )
    else:
        raise DeserializationError(
            "GetHostedZoneChangeBatchResponse.change_batch_summary required"
        )
    child_change_batch = el.find("ChangeBatch")
    if child_change_batch is not None:
        import capo_route_53.types.change_batch

        out["change_batch"] = capo_route_53.types.change_batch._deserialize_xml(
            child_change_batch
        )
    else:
        raise DeserializationError(
            "GetHostedZoneChangeBatchResponse.change_batch required"
        )
    return out
