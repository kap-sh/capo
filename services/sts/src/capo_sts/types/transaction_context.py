"""Generated from Smithy shape ``com.amazonaws.sts#TransactionContext``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.transaction_context_identity_provider_map_type


class TransactionContext(TypedDict, closed=True):
    identity_provider: NotRequired[
        "capo_sts.types.transaction_context_identity_provider_map_type.transactionContextIdentityProviderMapType"
    ]
    """<p>The session's <code>aws:TransactionContext/IdentityProvider/*</code> keys, keyed by the part of the key name after <code>aws:TransactionContext/IdentityProvider/</code>. Each value is up to 128 characters.</p> <p>The number of entries is bounded twice. IAM limits how many keys a context provider maps when you configure it on the identity provider, and Amazon Web Services STS rejects a session whose session token exceeds the maximum size with <code>PackedPolicyTooLarge</code>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: TransactionContext, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "identity_provider" in value:
        import capo_sts.types.transaction_context_identity_provider_map_type

        capo_sts.types.transaction_context_identity_provider_map_type.serialize_query(
            value["identity_provider"], pairs, f"{key_prefix}IdentityProvider"
        )


def deserialize_query(el: Element) -> TransactionContext:
    out: TransactionContext = {}  # type: ignore[typeddict-item]
    child_identity_provider = el.find("IdentityProvider")
    if child_identity_provider is not None:
        import capo_sts.types.transaction_context_identity_provider_map_type

        out["identity_provider"] = (
            capo_sts.types.transaction_context_identity_provider_map_type.deserialize_query(
                child_identity_provider
            )
        )
    return out


def redact_sensitive(value: TransactionContext) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "identity_provider" in value:
        import capo_sts.types.transaction_context_identity_provider_map_type

        out["identity_provider"] = (
            capo_sts.types.transaction_context_identity_provider_map_type.redact_sensitive(
                value["identity_provider"]
            )
        )
    return out
