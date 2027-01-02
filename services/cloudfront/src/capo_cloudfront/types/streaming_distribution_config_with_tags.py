"""Generated from Smithy shape ``com.amazonaws.cloudfront#StreamingDistributionConfigWithTags``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.streaming_distribution_config
    import capo_cloudfront.types.tags


class StreamingDistributionConfigWithTags(TypedDict, closed=True):
    streaming_distribution_config: "capo_cloudfront.types.streaming_distribution_config.StreamingDistributionConfig"
    """<p>A streaming distribution Configuration.</p>"""
    tags: "capo_cloudfront.types.tags.Tags"
    """<p>A complex type that contains zero or more <code>Tag</code> elements.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: StreamingDistributionConfigWithTags, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.streaming_distribution_config

    capo_cloudfront.types.streaming_distribution_config._serialize_xml(
        value["streaming_distribution_config"], el, "StreamingDistributionConfig"
    )
    import capo_cloudfront.types.tags

    capo_cloudfront.types.tags._serialize_xml(value["tags"], el, "Tags")
