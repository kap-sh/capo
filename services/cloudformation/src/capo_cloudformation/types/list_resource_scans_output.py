"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListResourceScansOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.resource_scan_summaries


class ListResourceScansOutput(TypedDict, closed=True):
    resource_scan_summaries: NotRequired[
        "capo_cloudformation.types.resource_scan_summaries.ResourceScanSummaries"
    ]
    """<p>The list of scans returned.</p>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>If the request doesn't return all the remaining results, <code>NextToken</code> is set to a token. To retrieve the next set of results, call <code>ListResourceScans</code> again and use that value for the <code>NextToken</code> parameter. If the request returns all results, <code>NextToken</code> is set to an empty string.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListResourceScansOutput:
    out: ListResourceScansOutput = {}  # type: ignore[typeddict-item]
    child_resource_scan_summaries = el.find("ResourceScanSummaries")
    if child_resource_scan_summaries is not None:
        import capo_cloudformation.types.resource_scan_summaries

        out["resource_scan_summaries"] = (
            capo_cloudformation.types.resource_scan_summaries._deserialize_query(
                child_resource_scan_summaries
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
