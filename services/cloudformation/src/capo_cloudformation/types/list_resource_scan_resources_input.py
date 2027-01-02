"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListResourceScanResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.resource_identifier
    import capo_cloudformation.types.resource_scan_id
    import capo_cloudformation.types.resource_scanner_max_results
    import capo_cloudformation.types.resource_type_prefix
    import capo_cloudformation.types.tag_key
    import capo_cloudformation.types.tag_value


class ListResourceScanResourcesInput(TypedDict, closed=True):
    resource_scan_id: NotRequired[
        "capo_cloudformation.types.resource_scan_id.ResourceScanId"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource scan.</p>"""
    resource_identifier: NotRequired[
        "capo_cloudformation.types.resource_identifier.ResourceIdentifier"
    ]
    """<p>If specified, the returned resources will have the specified resource identifier (or one of them in the case where the resource has multiple identifiers).</p>"""
    resource_type_prefix: NotRequired[
        "capo_cloudformation.types.resource_type_prefix.ResourceTypePrefix"
    ]
    """<p>If specified, the returned resources will be of any of the resource types with the specified prefix.</p>"""
    tag_key: NotRequired["capo_cloudformation.types.tag_key.TagKey"]
    """<p>If specified, the returned resources will have a matching tag key.</p>"""
    tag_value: NotRequired["capo_cloudformation.types.tag_value.TagValue"]
    """<p>If specified, the returned resources will have a matching tag value.</p>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    max_results: NotRequired[
        "capo_cloudformation.types.resource_scanner_max_results.ResourceScannerMaxResults"
    ]
    """<p>If the number of available results exceeds this maximum, the response includes a <code>NextToken</code> value that you can use for the <code>NextToken</code> parameter to get the next set of results. By default the <code>ListResourceScanResources</code> API action will return at most 100 results in each response. The maximum value is 100.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListResourceScanResourcesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_scan_id" in value:
        pairs.append((f"{key_prefix}ResourceScanId", str(value["resource_scan_id"])))
    if "resource_identifier" in value:
        pairs.append(
            (f"{key_prefix}ResourceIdentifier", str(value["resource_identifier"]))
        )
    if "resource_type_prefix" in value:
        pairs.append(
            (f"{key_prefix}ResourceTypePrefix", str(value["resource_type_prefix"]))
        )
    if "tag_key" in value:
        pairs.append((f"{key_prefix}TagKey", str(value["tag_key"])))
    if "tag_value" in value:
        pairs.append((f"{key_prefix}TagValue", str(value["tag_value"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
