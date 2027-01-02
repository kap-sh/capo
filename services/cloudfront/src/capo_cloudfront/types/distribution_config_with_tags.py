"""Generated from Smithy shape ``com.amazonaws.cloudfront#DistributionConfigWithTags``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_config
    import capo_cloudfront.types.tags


class DistributionConfigWithTags(TypedDict, closed=True):
    distribution_config: "capo_cloudfront.types.distribution_config.DistributionConfig"
    """<p>A distribution configuration.</p>"""
    tags: "capo_cloudfront.types.tags.Tags"
    """<p>A complex type that contains zero or more <code>Tag</code> elements.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DistributionConfigWithTags, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.distribution_config

    capo_cloudfront.types.distribution_config._serialize_xml(
        value["distribution_config"], el, "DistributionConfig"
    )
    import capo_cloudfront.types.tags

    capo_cloudfront.types.tags._serialize_xml(value["tags"], el, "Tags")


def _redact_sensitive(value: DistributionConfigWithTags) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "distribution_config" in value:
        import capo_cloudfront.types.distribution_config

        out["distribution_config"] = (
            capo_cloudfront.types.distribution_config._redact_sensitive(
                value["distribution_config"]
            )
        )
    return out
