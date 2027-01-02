"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateTrustStoreResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.string
    import capo_cloudfront.types.trust_store


class UpdateTrustStoreResult(TypedDict, closed=True):
    trust_store: NotRequired["capo_cloudfront.types.trust_store.TrustStore"]
    """<p>The trust store.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version identifier for the current version of the trust store.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> UpdateTrustStoreResult:
    out: UpdateTrustStoreResult = {}  # type: ignore[typeddict-item]
    child_trust_store = el.find("TrustStore")
    if child_trust_store is not None:
        import capo_cloudfront.types.trust_store

        out["trust_store"] = capo_cloudfront.types.trust_store._deserialize_xml(
            child_trust_store
        )
    return out
