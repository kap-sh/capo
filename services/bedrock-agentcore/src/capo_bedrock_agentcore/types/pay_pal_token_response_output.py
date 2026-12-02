"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PayPalTokenResponseOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.pay_pal_bearer_token_type
    import capo_bedrock_agentcore.types.pay_pal_environment_type
    import capo_bedrock_agentcore.types.pay_pal_scope_type


class PayPalTokenResponseOutput(TypedDict, closed=True):
    bearer_token: (
        "capo_bedrock_agentcore.types.pay_pal_bearer_token_type.PayPalBearerTokenType"
    )
    """Bearer credential for the Authorization header. A short-lived OAuth2 access token minted from the merchant's clientId/clientSecret. The caller applies it as `Authorization: Bearer <bearerToken>`."""
    token_expiry: NotRequired["int"]
    """Unix timestamp (seconds) when the bearer token expires."""
    scope: NotRequired[
        "capo_bedrock_agentcore.types.pay_pal_scope_type.PayPalScopeType"
    ]
    """Space-delimited OAuth2 scopes granted to the token, when PayPal returns them."""
    environment: NotRequired[
        "capo_bedrock_agentcore.types.pay_pal_environment_type.PayPalEnvironmentType"
    ]
    """The provider's PayPal environment. The bearer is valid only against this environment's API: https://api-m.paypal.com for LIVE, https://api-m.sandbox.paypal.com for SANDBOX."""


# --- restJson1 ser/de ---
def serialize_json(value: PayPalTokenResponseOutput) -> dict:
    out: dict = {}
    out["bearerToken"] = value["bearer_token"]
    if "token_expiry" in value:
        out["tokenExpiry"] = value["token_expiry"]
    if "scope" in value:
        out["scope"] = value["scope"]
    if "environment" in value:
        import capo_bedrock_agentcore.types.pay_pal_environment_type

        out["environment"] = (
            capo_bedrock_agentcore.types.pay_pal_environment_type.serialize_json(
                value["environment"]
            )
        )
    return out


def deserialize_json(data: dict) -> PayPalTokenResponseOutput:
    out: PayPalTokenResponseOutput = {}  # type: ignore[typeddict-item]
    if data.get("bearerToken") is not None:
        out["bearer_token"] = data["bearerToken"]
    else:
        out["bearer_token"] = ""
    if data.get("tokenExpiry") is not None:
        out["token_expiry"] = data["tokenExpiry"]
    if data.get("scope") is not None:
        out["scope"] = data["scope"]
    if data.get("environment") is not None:
        import capo_bedrock_agentcore.types.pay_pal_environment_type

        out["environment"] = (
            capo_bedrock_agentcore.types.pay_pal_environment_type.deserialize_json(
                data["environment"]
            )
        )
    return out


def redact_sensitive(value: PayPalTokenResponseOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "bearer_token" in value:
        out["bearer_token"] = "*** Sensitive Data Redacted ***"
    return out
