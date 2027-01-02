"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#GetTrustStoreRevocationContentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.revocation_id
    import capo_elastic_load_balancing_v2.types.trust_store_arn


class GetTrustStoreRevocationContentInput(TypedDict, closed=True):
    trust_store_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.trust_store_arn.TrustStoreArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the trust store.</p>"""
    revocation_id: NotRequired[
        "capo_elastic_load_balancing_v2.types.revocation_id.RevocationId"
    ]
    """<p>The revocation ID of the revocation file.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetTrustStoreRevocationContentInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "trust_store_arn" in value:
        pairs.append((f"{key_prefix}TrustStoreArn", str(value["trust_store_arn"])))
    if "revocation_id" in value:
        pairs.append((f"{key_prefix}RevocationId", str(value["revocation_id"])))
