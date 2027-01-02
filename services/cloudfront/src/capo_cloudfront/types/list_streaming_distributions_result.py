"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListStreamingDistributionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.streaming_distribution_list


class ListStreamingDistributionsResult(TypedDict, closed=True):
    streaming_distribution_list: NotRequired[
        "capo_cloudfront.types.streaming_distribution_list.StreamingDistributionList"
    ]
    """<p>The <code>StreamingDistributionList</code> type.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListStreamingDistributionsResult:
    out: ListStreamingDistributionsResult = {}  # type: ignore[typeddict-item]
    child_streaming_distribution_list = el.find("StreamingDistributionList")
    if child_streaming_distribution_list is not None:
        import capo_cloudfront.types.streaming_distribution_list

        out["streaming_distribution_list"] = (
            capo_cloudfront.types.streaming_distribution_list._deserialize_xml(
                child_streaming_distribution_list
            )
        )
    return out
