"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateStreamingDistributionWithTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.streaming_distribution_config_with_tags


class CreateStreamingDistributionWithTagsRequest(TypedDict, closed=True):
    streaming_distribution_config_with_tags: "capo_cloudfront.types.streaming_distribution_config_with_tags.StreamingDistributionConfigWithTags"
    """<p>The streaming distribution's configuration information.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateStreamingDistributionWithTagsRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.streaming_distribution_config_with_tags

    capo_cloudfront.types.streaming_distribution_config_with_tags._serialize_xml(
        value["streaming_distribution_config_with_tags"],
        el,
        "StreamingDistributionConfigWithTags",
    )
