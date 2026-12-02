"""Generated from Smithy shape ``com.amazonaws.route53#ListHostedZoneChangeBatchesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.change_batch_summaries
    import capo_route_53.types.pagination_token


class ListHostedZoneChangeBatchesResponse(TypedDict, closed=True):
    change_batch_summaries: (
        "capo_route_53.types.change_batch_summaries.ChangeBatchSummaries"
    )
    """<p>A summary of each change batch on this page of results. The list is empty if there are no change batches in the range that you specified.</p>"""
    next_token: NotRequired["capo_route_53.types.pagination_token.PaginationToken"]
    """<p>If there might be more change batches to list, a token that you can specify in the <code>NextToken</code> parameter of another request to get the next page of results. If there are no more change batches to list, the response doesn't include <code>NextToken</code>.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListHostedZoneChangeBatchesResponse, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_route_53.types.change_batch_summaries

    capo_route_53.types.change_batch_summaries.serialize_xml(
        value["change_batch_summaries"], el, "ChangeBatchSummaries"
    )
    if "next_token" in value:
        SubElement(el, "NextToken").text = str(value["next_token"])


def deserialize_xml(el: Element) -> ListHostedZoneChangeBatchesResponse:
    out: ListHostedZoneChangeBatchesResponse = {}  # type: ignore[typeddict-item]
    child_change_batch_summaries = el.find("ChangeBatchSummaries")
    if child_change_batch_summaries is not None:
        import capo_route_53.types.change_batch_summaries

        out["change_batch_summaries"] = (
            capo_route_53.types.change_batch_summaries.deserialize_xml(
                child_change_batch_summaries
            )
        )
    else:
        out["change_batch_summaries"] = []
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
