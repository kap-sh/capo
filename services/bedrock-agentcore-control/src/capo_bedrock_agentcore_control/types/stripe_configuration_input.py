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
    """<p>Where the restricted key is stored. If you provide <code>restrictedKey</code> and omit this field, <code>MANAGED</code> is used.</p> <ul> <li> <p> <code>MANAGED</code> - AgentCore stores the restricted key that you provide in <code>restrictedKey</code>.</p> </li> <li> <p> <code>EXTERNAL</code> - The restricted key is in your own Amazon Web Services Secrets Manager secret, referenced by <code>restrictedKeyConfig</code>.</p> </li> </ul>"""
    restricted_key_config: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_reference.SecretReference"
    ]
    """Secrets Manager reference to a restricted key the merchant owns (EXTERNAL). Preferred over restrictedKey: the value never travels through this API, so it stays out of the CloudTrail request body and out of shell history. Mutually exclusive with restrictedKey."""
    publishable_key: NotRequired[
        "capo_bedrock_agentcore_control.types.stripe_publishable_key_type.StripePublishableKeyType"
    ]
    """<p>The Stripe publishable key, which begins with <code>pk_live_</code> or <code>pk_test_</code>. Optional. Its mode must match the restricted key's: use <code>pk_test_</code> with <code>rk_test_</code> and <code>pk_live_</code> with <code>rk_live_</code>.</p>"""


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
