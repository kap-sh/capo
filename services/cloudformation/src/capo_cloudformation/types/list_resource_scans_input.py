"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListResourceScansInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.resource_scanner_max_results
    import capo_cloudformation.types.scan_type


class ListResourceScansInput(TypedDict, closed=True):
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    max_results: NotRequired[
        "capo_cloudformation.types.resource_scanner_max_results.ResourceScannerMaxResults"
    ]
    """<p>If the number of available results exceeds this maximum, the response includes a <code>NextToken</code> value that you can use for the <code>NextToken</code> parameter to get the next set of results. The default value is 10. The maximum value is 100.</p>"""
    scan_type_filter: NotRequired["capo_cloudformation.types.scan_type.ScanType"]
    """<p>The scan type that you want to get summary information about. The default is <code>FULL</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListResourceScansInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "scan_type_filter" in value:
        import capo_cloudformation.types.scan_type

        capo_cloudformation.types.scan_type._serialize_query(
            value["scan_type_filter"], pairs, f"{key_prefix}ScanTypeFilter"
        )
