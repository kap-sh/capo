"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateStreamingDistributionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.streaming_distribution_config
    import capo_cloudfront.types.string


class UpdateStreamingDistributionRequest(TypedDict, closed=True):
    streaming_distribution_config: "capo_cloudfront.types.streaming_distribution_config.StreamingDistributionConfig"
    """<p>The streaming distribution's configuration information.</p>"""
    id: "capo_cloudfront.types.string.string"
    """<p>The streaming distribution's id.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The value of the <code>ETag</code> header that you received when retrieving the streaming distribution's configuration. For example: <code>E2QWRUHAPOMQZL</code>.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: UpdateStreamingDistributionRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.streaming_distribution_config

    capo_cloudfront.types.streaming_distribution_config._serialize_xml(
        value["streaming_distribution_config"], el, "StreamingDistributionConfig"
    )
