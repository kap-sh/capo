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
    """<p>A short-lived PayPal OAuth 2.0 access token, created from the client ID and client secret that the payment credential provider stores. Send it in the <code>Authorization</code> header of PayPal API requests as a bearer token.</p>"""
    token_expiry: NotRequired["int"]
    """<p>The time when the access token expires, as a Unix timestamp in seconds.</p>"""
    scope: NotRequired[
        "capo_bedrock_agentcore.types.pay_pal_scope_type.PayPalScopeType"
    ]
    """<p>The OAuth 2.0 scopes granted to the access token, separated by spaces. Returned when PayPal provides them.</p>"""
    environment: NotRequired[
        "capo_bedrock_agentcore.types.pay_pal_environment_type.PayPalEnvironmentType"
    ]
    """<p>The PayPal environment that the access token is valid in. Use the token only with that environment's API. Valid values:</p> <ul> <li> <p> <code>LIVE</code> - The PayPal live environment (<code>https://api-m.paypal.com</code>).</p> </li> <li> <p> <code>SANDBOX</code> - The PayPal sandbox environment (<code>https://api-m.sandbox.paypal.com</code>).</p> </li> </ul>"""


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
