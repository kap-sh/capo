"""Generated from Smithy shape ``com.amazonaws.cloudfront#ConflictingAlias``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class ConflictingAlias(TypedDict, closed=True):
    alias: NotRequired["capo_cloudfront.types.string.string"]
    """<p>An alias (also called a CNAME).</p>"""
    distribution_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The (partially hidden) ID of the CloudFront standard distribution associated with the alias.</p>"""
    account_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The (partially hidden) ID of the Amazon Web Services account that owns the standard distribution that's associated with the alias.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ConflictingAlias:
    out: ConflictingAlias = {}  # type: ignore[typeddict-item]
    child_alias = el.find("Alias")
    if child_alias is not None:
        out["alias"] = str(child_alias.text or "")
    child_distribution_id = el.find("DistributionId")
    if child_distribution_id is not None:
        out["distribution_id"] = str(child_distribution_id.text or "")
    child_account_id = el.find("AccountId")
    if child_account_id is not None:
        out["account_id"] = str(child_account_id.text or "")
    return out
