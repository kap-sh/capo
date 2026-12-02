"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#StripeConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore_control.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.secret
    import capo_bedrock_agentcore_control.types.secret_json_key_type
    import capo_bedrock_agentcore_control.types.secret_source_type
    import capo_bedrock_agentcore_control.types.stripe_connected_account_id_type
    import capo_bedrock_agentcore_control.types.stripe_publishable_key_type


class StripeConfigurationOutput(TypedDict, closed=True):
    restricted_key_arn: "capo_bedrock_agentcore_control.types.secret.Secret"
    """Secrets Manager ARN of the restricted key. Always present: a MANUAL provider either points at the merchant's own secret (EXTERNAL) or at the service-linked secret AgentCore wrote (MANAGED)."""
    restricted_key_json_key: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_json_key_type.SecretJsonKeyType"
    ]
    """The key within the Secrets Manager secret's JSON payload that holds the restricted key. Present only when the secret stores the value under a named key rather than as the whole payload."""
    restricted_key_source: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_source_type.SecretSourceType"
    ]
    """Where the restricted key is stored: MANAGED (inline) or EXTERNAL (Secrets Manager reference)."""
    connected_account_id: NotRequired[
        "capo_bedrock_agentcore_control.types.stripe_connected_account_id_type.StripeConnectedAccountIdType"
    ]
    """The Stripe account the restricted key belongs to. Reserved, and not populated yet: resolving it needs a Stripe GET /v1/account call the service does not make. Treat it as server-written and immutable — no request member sets it, and an update carries the stored value forward untouched. The check that a rotated key still belongs to the same Stripe account is NOT implemented, so do not rely on this field as a control."""
    publishable_key: NotRequired[
        "capo_bedrock_agentcore_control.types.stripe_publishable_key_type.StripePublishableKeyType"
    ]
    """Stripe publishable key stored on the provider record. Present only when the merchant supplied one at create/update. Public by design, so it is echoed in plaintext, not as a secret ARN."""


# --- restJson1 ser/de ---
def serialize_json(value: StripeConfigurationOutput) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.secret

    out["restrictedKeyArn"] = (
        capo_bedrock_agentcore_control.types.secret.serialize_json(
            value["restricted_key_arn"]
        )
    )
    if "restricted_key_json_key" in value:
        out["restrictedKeyJsonKey"] = value["restricted_key_json_key"]
    if "restricted_key_source" in value:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["restrictedKeySource"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.serialize_json(
                value["restricted_key_source"]
            )
        )
    if "connected_account_id" in value:
        out["connectedAccountId"] = value["connected_account_id"]
    if "publishable_key" in value:
        out["publishableKey"] = value["publishable_key"]
    return out


def deserialize_json(data: dict) -> StripeConfigurationOutput:
    out: StripeConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("restrictedKeyArn") is not None:
        import capo_bedrock_agentcore_control.types.secret

        out["restricted_key_arn"] = (
            capo_bedrock_agentcore_control.types.secret.deserialize_json(
                data["restrictedKeyArn"]
            )
        )
    else:
        raise DeserializationError(
            "StripeConfigurationOutput.restricted_key_arn required"
        )
    if data.get("restrictedKeyJsonKey") is not None:
        out["restricted_key_json_key"] = data["restrictedKeyJsonKey"]
    if data.get("restrictedKeySource") is not None:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["restricted_key_source"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.deserialize_json(
                data["restrictedKeySource"]
            )
        )
    if data.get("connectedAccountId") is not None:
        out["connected_account_id"] = data["connectedAccountId"]
    if data.get("publishableKey") is not None:
        out["publishable_key"] = data["publishableKey"]
    return out
