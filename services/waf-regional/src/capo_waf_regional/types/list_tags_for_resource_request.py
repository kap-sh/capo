"""Generated from Smithy shape ``com.amazonaws.wafregional#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.next_marker
    import capo_waf_regional.types.pagination_limit
    import capo_waf_regional.types.resource_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p></p>"""
    limit: NotRequired["capo_waf_regional.types.pagination_limit.PaginationLimit"]
    """<p></p>"""
    resource_arn: "capo_waf_regional.types.resource_arn.ResourceArn"
    """<p></p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    if "next_marker" in value:
        out["NextMarker"] = value["next_marker"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    out["ResourceARN"] = value["resource_arn"]
    return out
