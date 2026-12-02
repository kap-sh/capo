"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#StripeTokenResponseOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.stripe_bearer_token_type
    import capo_bedrock_agentcore.types.stripe_publishable_key_type


class StripeTokenResponseOutput(TypedDict, closed=True):
    bearer_token: (
        "capo_bedrock_agentcore.types.stripe_bearer_token_type.StripeBearerTokenType"
    )
    """Bearer credential for the Authorization header. A merchant-created restricted key (rk_live_* or rk_test_*) for a MANUAL connector. The caller applies it as `Authorization: Bearer <bearerToken>`."""
    publishable_key: NotRequired[
        "capo_bedrock_agentcore.types.stripe_publishable_key_type.StripePublishableKeyType"
    ]
    """Stripe publishable key (pk_live_* or pk_test_*). Present only when one is stored on the provider. Public by design, so the caller returns it to the browser for the Payment Element."""


# --- restJson1 ser/de ---
def serialize_json(value: StripeTokenResponseOutput) -> dict:
    out: dict = {}
    out["bearerToken"] = value["bearer_token"]
    if "publishable_key" in value:
        out["publishableKey"] = value["publishable_key"]
    return out


def deserialize_json(data: dict) -> StripeTokenResponseOutput:
    out: StripeTokenResponseOutput = {}  # type: ignore[typeddict-item]
    if data.get("bearerToken") is not None:
        out["bearer_token"] = data["bearerToken"]
    else:
        out["bearer_token"] = ""
    if data.get("publishableKey") is not None:
        out["publishable_key"] = data["publishableKey"]
    return out


def redact_sensitive(value: StripeTokenResponseOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "bearer_token" in value:
        out["bearer_token"] = "*** Sensitive Data Redacted ***"
    return out
