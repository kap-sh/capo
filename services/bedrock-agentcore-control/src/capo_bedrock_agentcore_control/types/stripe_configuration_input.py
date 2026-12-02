"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#StripeConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.default_stripe_restricted_key_type
    import capo_bedrock_agentcore_control.types.secret_reference
    import capo_bedrock_agentcore_control.types.secret_source_type
    import capo_bedrock_agentcore_control.types.stripe_publishable_key_type


class StripeConfigurationInput(TypedDict, closed=True):
    restricted_key: "capo_bedrock_agentcore_control.types.default_stripe_restricted_key_type.DefaultStripeRestrictedKeyType"
    """The restricted key value, supplied inline. Use this when AgentCore should own the secret (MANAGED): the service stores the value in a service-linked Secrets Manager secret. Mutually exclusive with restrictedKeyConfig."""
    restricted_key_source: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_source_type.SecretSourceType"
    ]
    """Who owns the Secrets Manager secret: MANAGED for AgentCore, EXTERNAL for the merchant. Optional — supply restrictedKey inline and MANAGED is implied, matching CoinbaseCDP and StripePrivy."""
    restricted_key_config: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_reference.SecretReference"
    ]
    """Secrets Manager reference to a restricted key the merchant owns (EXTERNAL). Preferred over restrictedKey: the value never travels through this API, so it stays out of the CloudTrail request body and out of shell history. Mutually exclusive with restrictedKey."""
    publishable_key: NotRequired[
        "capo_bedrock_agentcore_control.types.stripe_publishable_key_type.StripePublishableKeyType"
    ]
    """Stripe publishable key (pk_live_* or pk_test_*). Optional. Public by Stripe's design, so it is stored as a plain attribute on the provider record, never in Secrets Manager. Its mode must match the restricted key's (pk_test_ with rk_test_, pk_live_ with rk_live_)."""


# --- restJson1 ser/de ---
def serialize_json(value: StripeConfigurationInput) -> dict:
    out: dict = {}
    out["restrictedKey"] = value.get("restricted_key", "")
    if "restricted_key_source" in value:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["restrictedKeySource"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.serialize_json(
                value["restricted_key_source"]
            )
        )
    if "restricted_key_config" in value:
        import capo_bedrock_agentcore_control.types.secret_reference

        out["restrictedKeyConfig"] = (
            capo_bedrock_agentcore_control.types.secret_reference.serialize_json(
                value["restricted_key_config"]
            )
        )
    if "publishable_key" in value:
        out["publishableKey"] = value["publishable_key"]
    return out


def deserialize_json(data: dict) -> StripeConfigurationInput:
    out: StripeConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("restrictedKey") is not None:
        out["restricted_key"] = data["restrictedKey"]
    else:
        out["restricted_key"] = ""
    if data.get("restrictedKeySource") is not None:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["restricted_key_source"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.deserialize_json(
                data["restrictedKeySource"]
            )
        )
    if data.get("restrictedKeyConfig") is not None:
        import capo_bedrock_agentcore_control.types.secret_reference

        out["restricted_key_config"] = (
            capo_bedrock_agentcore_control.types.secret_reference.deserialize_json(
                data["restrictedKeyConfig"]
            )
        )
    if data.get("publishableKey") is not None:
        out["publishable_key"] = data["publishableKey"]
    return out


def redact_sensitive(value: StripeConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "restricted_key" in value:
        out["restricted_key"] = "*** Sensitive Data Redacted ***"
    return out
