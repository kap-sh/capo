"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DescribeTrustStoreRevocationResponse``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.describe_trust_store_revocation

DescribeTrustStoreRevocationResponse: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.describe_trust_store_revocation.DescribeTrustStoreRevocation"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeTrustStoreRevocationResponse:
    import capo_elastic_load_balancing_v2.types.describe_trust_store_revocation

    out: DescribeTrustStoreRevocationResponse = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.describe_trust_store_revocation._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> DescribeTrustStoreRevocationResponse:
    import capo_elastic_load_balancing_v2.types.describe_trust_store_revocation

    out: DescribeTrustStoreRevocationResponse = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.describe_trust_store_revocation._deserialize_query(
                child
            )
        )
    return out
