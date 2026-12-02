"""Generated from Smithy shape ``com.amazonaws.sts#TrustedIdentityPropagationContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.origin_identity
    import capo_sts.types.transaction_context


class TrustedIdentityPropagationContext(TypedDict, closed=True):
    origin_identity: NotRequired["capo_sts.types.origin_identity.OriginIdentity"]
    """<p>The identity of the end user on whose behalf the session acts.</p>"""
    transaction_context: NotRequired[
        "capo_sts.types.transaction_context.TransactionContext"
    ]
    """<p>Additional claims about the request that the identity provider asserted.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: TrustedIdentityPropagationContext, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "origin_identity" in value:
        import capo_sts.types.origin_identity

        capo_sts.types.origin_identity.serialize_query(
            value["origin_identity"], pairs, f"{key_prefix}OriginIdentity"
        )
    if "transaction_context" in value:
        import capo_sts.types.transaction_context

        capo_sts.types.transaction_context.serialize_query(
            value["transaction_context"], pairs, f"{key_prefix}TransactionContext"
        )


def deserialize_query(el: Element) -> TrustedIdentityPropagationContext:
    out: TrustedIdentityPropagationContext = {}  # type: ignore[typeddict-item]
    child_origin_identity = el.find("OriginIdentity")
    if child_origin_identity is not None:
        import capo_sts.types.origin_identity

        out["origin_identity"] = capo_sts.types.origin_identity.deserialize_query(
            child_origin_identity
        )
    child_transaction_context = el.find("TransactionContext")
    if child_transaction_context is not None:
        import capo_sts.types.transaction_context

        out["transaction_context"] = (
            capo_sts.types.transaction_context.deserialize_query(
                child_transaction_context
            )
        )
    return out
