"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListResourceScanRelatedResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.boxed_max_results
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.resource_scan_id
    import capo_cloudformation.types.scanned_resource_identifiers


class ListResourceScanRelatedResourcesInput(TypedDict, closed=True):
    resource_scan_id: NotRequired[
        "capo_cloudformation.types.resource_scan_id.ResourceScanId"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource scan.</p>"""
    resources: NotRequired[
        "capo_cloudformation.types.scanned_resource_identifiers.ScannedResourceIdentifiers"
    ]
    """<p>The list of resources for which you want to get the related resources. Up to 100 resources can be provided.</p>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    max_results: NotRequired[
        "capo_cloudformation.types.boxed_max_results.BoxedMaxResults"
    ]
    """<p>If the number of available results exceeds this maximum, the response includes a <code>NextToken</code> value that you can use for the <code>NextToken</code> parameter to get the next set of results. By default the <code>ListResourceScanRelatedResources</code> API action will return up to 100 results in each response. The maximum value is 100.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListResourceScanRelatedResourcesInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_scan_id" in value:
        pairs.append((f"{key_prefix}ResourceScanId", str(value["resource_scan_id"])))
    if "resources" in value:
        import capo_cloudformation.types.scanned_resource_identifiers

        capo_cloudformation.types.scanned_resource_identifiers._serialize_query(
            value["resources"], pairs, f"{key_prefix}Resources"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
