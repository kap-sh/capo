"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateStreamingDistributionWithTagsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.streaming_distribution
    import capo_cloudfront.types.string


class CreateStreamingDistributionWithTagsResult(TypedDict, closed=True):
    streaming_distribution: NotRequired[
        "capo_cloudfront.types.streaming_distribution.StreamingDistribution"
    ]
    """<p>The streaming distribution's information.</p>"""
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The fully qualified URI of the new streaming distribution resource just created.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the distribution created.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateStreamingDistributionWithTagsResult:
    out: CreateStreamingDistributionWithTagsResult = {}  # type: ignore[typeddict-item]
    child_streaming_distribution = el.find("StreamingDistribution")
    if child_streaming_distribution is not None:
        import capo_cloudfront.types.streaming_distribution

        out["streaming_distribution"] = (
            capo_cloudfront.types.streaming_distribution._deserialize_xml(
                child_streaming_distribution
            )
        )
    return out
