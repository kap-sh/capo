"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateStreamingDistributionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.streaming_distribution_config


class CreateStreamingDistributionRequest(TypedDict, closed=True):
    streaming_distribution_config: "capo_cloudfront.types.streaming_distribution_config.StreamingDistributionConfig"
    """<p>The streaming distribution's configuration information.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateStreamingDistributionRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.streaming_distribution_config

    capo_cloudfront.types.streaming_distribution_config._serialize_xml(
        value["streaming_distribution_config"], el, "StreamingDistributionConfig"
    )
