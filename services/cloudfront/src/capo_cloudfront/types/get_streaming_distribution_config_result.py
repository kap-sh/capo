"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetStreamingDistributionConfigResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.streaming_distribution_config
    import capo_cloudfront.types.string


class GetStreamingDistributionConfigResult(TypedDict, closed=True):
    streaming_distribution_config: NotRequired[
        "capo_cloudfront.types.streaming_distribution_config.StreamingDistributionConfig"
    ]
    """<p>The streaming distribution's configuration information.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the configuration. For example: <code>E2QWRUHAPOMQZL</code>. </p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetStreamingDistributionConfigResult:
    out: GetStreamingDistributionConfigResult = {}  # type: ignore[typeddict-item]
    child_streaming_distribution_config = el.find("StreamingDistributionConfig")
    if child_streaming_distribution_config is not None:
        import capo_cloudfront.types.streaming_distribution_config

        out["streaming_distribution_config"] = (
            capo_cloudfront.types.streaming_distribution_config._deserialize_xml(
                child_streaming_distribution_config
            )
        )
    return out
