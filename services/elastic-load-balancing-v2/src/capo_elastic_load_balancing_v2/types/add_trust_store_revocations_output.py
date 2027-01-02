"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#AddTrustStoreRevocationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.trust_store_revocations


class AddTrustStoreRevocationsOutput(TypedDict, closed=True):
    trust_store_revocations: NotRequired[
        "capo_elastic_load_balancing_v2.types.trust_store_revocations.TrustStoreRevocations"
    ]
    """<p>Information about the revocation file added to the trust store.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AddTrustStoreRevocationsOutput:
    out: AddTrustStoreRevocationsOutput = {}  # type: ignore[typeddict-item]
    child_trust_store_revocations = el.find("TrustStoreRevocations")
    if child_trust_store_revocations is not None:
        import capo_elastic_load_balancing_v2.types.trust_store_revocations

        out["trust_store_revocations"] = (
            capo_elastic_load_balancing_v2.types.trust_store_revocations._deserialize_query(
                child_trust_store_revocations
            )
        )
    return out
