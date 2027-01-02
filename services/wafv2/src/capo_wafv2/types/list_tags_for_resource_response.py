"""Generated from Smithy shape ``com.amazonaws.wafv2#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.next_marker
    import capo_wafv2.types.tag_info_for_resource


class ListTagsForResourceResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_wafv2.types.next_marker.NextMarker"]
    """<p>When you request a list of objects with a <code>Limit</code> setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a <code>NextMarker</code> value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.</p>"""
    tag_info_for_resource: NotRequired[
        "capo_wafv2.types.tag_info_for_resource.TagInfoForResource"
    ]
    """<p>The collection of tagging definitions for the resource. If you specified a <code>Limit</code> in your request, this might not be the full list. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("TagInfoForResource") is not None:
        import capo_wafv2.types.tag_info_for_resource

        out["tag_info_for_resource"] = (
            capo_wafv2.types.tag_info_for_resource._deserialize_aws_json_1_1(
                data["TagInfoForResource"]
            )
        )
    return out
