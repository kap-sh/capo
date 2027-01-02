"""Generated from Smithy shape ``com.amazonaws.cloudfront#CopyDistributionResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution
    import capo_cloudfront.types.string


class CopyDistributionResult(TypedDict, closed=True):
    distribution: NotRequired["capo_cloudfront.types.distribution.Distribution"]
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The URL of the staging distribution.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version identifier for the current version of the staging distribution.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CopyDistributionResult:
    out: CopyDistributionResult = {}  # type: ignore[typeddict-item]
    child_distribution = el.find("Distribution")
    if child_distribution is not None:
        import capo_cloudfront.types.distribution

        out["distribution"] = capo_cloudfront.types.distribution._deserialize_xml(
            child_distribution
        )
    return out


def _redact_sensitive(value: CopyDistributionResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "distribution" in value:
        import capo_cloudfront.types.distribution

        out["distribution"] = capo_cloudfront.types.distribution._redact_sensitive(
            value["distribution"]
        )
    return out
