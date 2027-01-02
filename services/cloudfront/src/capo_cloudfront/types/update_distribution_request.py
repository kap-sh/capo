"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateDistributionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_config
    import capo_cloudfront.types.string


class UpdateDistributionRequest(TypedDict, closed=True):
    distribution_config: "capo_cloudfront.types.distribution_config.DistributionConfig"
    """<p>The distribution's configuration information.</p>"""
    id: "capo_cloudfront.types.string.string"
    """<p>The distribution's id.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The value of the <code>ETag</code> header that you received when retrieving the distribution's configuration. For example: <code>E2QWRUHAPOMQZL</code>.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: UpdateDistributionRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.distribution_config

    capo_cloudfront.types.distribution_config._serialize_xml(
        value["distribution_config"], el, "DistributionConfig"
    )


def _redact_sensitive(value: UpdateDistributionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "distribution_config" in value:
        import capo_cloudfront.types.distribution_config

        out["distribution_config"] = (
            capo_cloudfront.types.distribution_config._redact_sensitive(
                value["distribution_config"]
            )
        )
    return out
