"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#AddTrustStoreRevocationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.revocation_contents
    import capo_elastic_load_balancing_v2.types.trust_store_arn


class AddTrustStoreRevocationsInput(TypedDict, closed=True):
    trust_store_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.trust_store_arn.TrustStoreArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the trust store.</p>"""
    revocation_contents: NotRequired[
        "capo_elastic_load_balancing_v2.types.revocation_contents.RevocationContents"
    ]
    """<p>The revocation file to add.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AddTrustStoreRevocationsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "trust_store_arn" in value:
        pairs.append((f"{key_prefix}TrustStoreArn", str(value["trust_store_arn"])))
    if "revocation_contents" in value:
        import capo_elastic_load_balancing_v2.types.revocation_contents

        capo_elastic_load_balancing_v2.types.revocation_contents._serialize_query(
            value["revocation_contents"], pairs, f"{key_prefix}RevocationContents"
        )
