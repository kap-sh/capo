"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PayPalConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore_control.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.pay_pal_client_id_type
    import capo_bedrock_agentcore_control.types.pay_pal_environment_type
    import capo_bedrock_agentcore_control.types.secret
    import capo_bedrock_agentcore_control.types.secret_json_key_type
    import capo_bedrock_agentcore_control.types.secret_source_type


class PayPalConfigurationOutput(TypedDict, closed=True):
    client_id: (
        "capo_bedrock_agentcore_control.types.pay_pal_client_id_type.PayPalClientIdType"
    )
    """PayPal REST app client ID."""
    client_secret_arn: "capo_bedrock_agentcore_control.types.secret.Secret"
    """ARN of the secret that holds the client secret."""
    client_secret_json_key: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_json_key_type.SecretJsonKeyType"
    ]
    """<p>The key in the secret's JSON value that holds the client secret. Present only when the secret stores the client secret under a named key.</p>"""
    client_secret_source: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_source_type.SecretSourceType"
    ]
    """<p>Where the client secret is stored.</p> <ul> <li> <p> <code>MANAGED</code> - AgentCore stores the client secret.</p> </li> <li> <p> <code>EXTERNAL</code> - The client secret is in your own Amazon Web Services Secrets Manager secret.</p> </li> </ul>"""
    environment: "capo_bedrock_agentcore_control.types.pay_pal_environment_type.PayPalEnvironmentType"
    """<p>The PayPal environment that the REST app belongs to.</p> <ul> <li> <p> <code>LIVE</code> - The PayPal production environment.</p> </li> <li> <p> <code>SANDBOX</code> - The PayPal sandbox environment, for testing.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: PayPalConfigurationOutput) -> dict:
    out: dict = {}
    out["clientId"] = value["client_id"]
    import capo_bedrock_agentcore_control.types.secret

    out["clientSecretArn"] = capo_bedrock_agentcore_control.types.secret.serialize_json(
        value["client_secret_arn"]
    )
    if "client_secret_json_key" in value:
        out["clientSecretJsonKey"] = value["client_secret_json_key"]
    if "client_secret_source" in value:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["clientSecretSource"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.serialize_json(
                value["client_secret_source"]
            )
        )
    import capo_bedrock_agentcore_control.types.pay_pal_environment_type

    out["environment"] = (
        capo_bedrock_agentcore_control.types.pay_pal_environment_type.serialize_json(
            value["environment"]
        )
    )
    return out


def deserialize_json(data: dict) -> PayPalConfigurationOutput:
    out: PayPalConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("clientId") is not None:
        out["client_id"] = data["clientId"]
    else:
        out["client_id"] = ""
    if data.get("clientSecretArn") is not None:
        import capo_bedrock_agentcore_control.types.secret

        out["client_secret_arn"] = (
            capo_bedrock_agentcore_control.types.secret.deserialize_json(
                data["clientSecretArn"]
            )
        )
    else:
        raise DeserializationError(
            "PayPalConfigurationOutput.client_secret_arn required"
        )
    if data.get("clientSecretJsonKey") is not None:
        out["client_secret_json_key"] = data["clientSecretJsonKey"]
    if data.get("clientSecretSource") is not None:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["client_secret_source"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.deserialize_json(
                data["clientSecretSource"]
            )
        )
    if data.get("environment") is not None:
        import capo_bedrock_agentcore_control.types.pay_pal_environment_type

        out["environment"] = (
            capo_bedrock_agentcore_control.types.pay_pal_environment_type.deserialize_json(
                data["environment"]
            )
        )
    else:
        import typing

        out["environment"] = typing.cast(
            "capo_bedrock_agentcore_control.types.pay_pal_environment_type.PayPalEnvironmentType",
            "",
        )
    return out
