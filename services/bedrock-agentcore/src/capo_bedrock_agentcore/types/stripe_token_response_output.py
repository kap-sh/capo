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
    """<p>The Stripe restricted key that the payment credential provider stores, with the <code>rk_live_</code> or <code>rk_test_</code> prefix. Send it in the <code>Authorization</code> header of Stripe API requests as a bearer token.</p>"""
    publishable_key: NotRequired[
        "capo_bedrock_agentcore.types.stripe_publishable_key_type.StripePublishableKeyType"
    ]
    """<p>The Stripe publishable key, with the <code>pk_live_</code> or <code>pk_test_</code> prefix. Returned only when the payment credential provider stores one. A publishable key is meant for browser code, such as the Stripe Payment Element.</p>"""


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
