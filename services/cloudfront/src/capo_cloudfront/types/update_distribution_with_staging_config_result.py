"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateDistributionWithStagingConfigResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution
    import capo_cloudfront.types.string


class UpdateDistributionWithStagingConfigResult(TypedDict, closed=True):
    distribution: NotRequired["capo_cloudfront.types.distribution.Distribution"]
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the primary distribution (after it's updated).</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> UpdateDistributionWithStagingConfigResult:
    out: UpdateDistributionWithStagingConfigResult = {}  # type: ignore[typeddict-item]
    child_distribution = el.find("Distribution")
    if child_distribution is not None:
        import capo_cloudfront.types.distribution

        out["distribution"] = capo_cloudfront.types.distribution._deserialize_xml(
            child_distribution
        )
    return out


def _redact_sensitive(
    value: UpdateDistributionWithStagingConfigResult,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "distribution" in value:
        import capo_cloudfront.types.distribution

        out["distribution"] = capo_cloudfront.types.distribution._redact_sensitive(
            value["distribution"]
        )
    return out
