"""Generated from Smithy shape ``com.amazonaws.sts#GetTrustBundlesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.trust_bundle_list_type


class GetTrustBundlesResponse(TypedDict, closed=True):
    trust_bundles: NotRequired[
        "capo_sts.types.trust_bundle_list_type.trustBundleListType"
    ]
    """<p>The trust bundles for the provider, one for each trust domain. Currently, this list contains one trust bundle, for the trust domain of the provider.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetTrustBundlesResponse:
    out: GetTrustBundlesResponse = {}  # type: ignore[typeddict-item]
    child_trust_bundles = el.find("TrustBundles")
    if child_trust_bundles is not None:
        import capo_sts.types.trust_bundle_list_type

        out["trust_bundles"] = capo_sts.types.trust_bundle_list_type._deserialize_query(
            child_trust_bundles
        )
    return out
