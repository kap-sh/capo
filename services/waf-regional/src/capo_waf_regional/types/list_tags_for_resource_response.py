"""Generated from Smithy shape ``com.amazonaws.wafregional#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.next_marker
    import capo_waf_regional.types.tag_info_for_resource


class ListTagsForResourceResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p></p>"""
    tag_info_for_resource: NotRequired[
        "capo_waf_regional.types.tag_info_for_resource.TagInfoForResource"
    ]
    """<p></p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("TagInfoForResource") is not None:
        import capo_waf_regional.types.tag_info_for_resource

        out["tag_info_for_resource"] = (
            capo_waf_regional.types.tag_info_for_resource._deserialize_aws_json_1_1(
                data["TagInfoForResource"]
            )
        )
    return out
