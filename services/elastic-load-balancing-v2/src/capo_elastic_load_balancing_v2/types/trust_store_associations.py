"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TrustStoreAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.trust_store_association

TrustStoreAssociations: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.trust_store_association.TrustStoreAssociation"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TrustStoreAssociations:
    import capo_elastic_load_balancing_v2.types.trust_store_association

    out: TrustStoreAssociations = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.trust_store_association._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TrustStoreAssociations:
    import capo_elastic_load_balancing_v2.types.trust_store_association

    out: TrustStoreAssociations = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.trust_store_association._deserialize_query(
                child
            )
        )
    return out
