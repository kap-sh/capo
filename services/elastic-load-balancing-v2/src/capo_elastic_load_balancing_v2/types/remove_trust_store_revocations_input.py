"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RemoveTrustStoreRevocationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.revocation_ids
    import capo_elastic_load_balancing_v2.types.trust_store_arn


class RemoveTrustStoreRevocationsInput(TypedDict, closed=True):
    trust_store_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.trust_store_arn.TrustStoreArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the trust store.</p>"""
    revocation_ids: NotRequired[
        "capo_elastic_load_balancing_v2.types.revocation_ids.RevocationIds"
    ]
    """<p>The revocation IDs of the revocation files you want to remove.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RemoveTrustStoreRevocationsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "trust_store_arn" in value:
        pairs.append((f"{key_prefix}TrustStoreArn", str(value["trust_store_arn"])))
    if "revocation_ids" in value:
        import capo_elastic_load_balancing_v2.types.revocation_ids

        capo_elastic_load_balancing_v2.types.revocation_ids._serialize_query(
            value["revocation_ids"], pairs, f"{key_prefix}RevocationIds"
        )
