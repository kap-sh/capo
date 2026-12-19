"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PayPalConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.default_pay_pal_client_secret_type
    import capo_bedrock_agentcore_control.types.pay_pal_client_id_type
    import capo_bedrock_agentcore_control.types.pay_pal_environment_type
    import capo_bedrock_agentcore_control.types.secret_reference
    import capo_bedrock_agentcore_control.types.secret_source_type


class PayPalConfigurationInput(TypedDict, closed=True):
    client_id: (
        "capo_bedrock_agentcore_control.types.pay_pal_client_id_type.PayPalClientIdType"
    )
    """PayPal REST app client ID."""
    client_secret: "capo_bedrock_agentcore_control.types.default_pay_pal_client_secret_type.DefaultPayPalClientSecretType"
    """Inline client secret. AgentCore stores it for you (clientSecretSource MANAGED). Mutually exclusive with clientSecretConfig."""
    client_secret_source: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_source_type.SecretSourceType"
    ]
    """<p>Where the client secret is stored. If you provide <code>clientSecret</code> and omit this field, <code>MANAGED</code> is used.</p> <ul> <li> <p> <code>MANAGED</code> - AgentCore stores the client secret that you provide in <code>clientSecret</code>.</p> </li> <li> <p> <code>EXTERNAL</code> - The client secret is in your own Amazon Web Services Secrets Manager secret, referenced by <code>clientSecretConfig</code>.</p> </li> </ul>"""
    client_secret_config: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_reference.SecretReference"
    ]
    """Reference to your Secrets Manager secret that holds the client secret (EXTERNAL). Mutually exclusive with clientSecret."""
    environment: "capo_bedrock_agentcore_control.types.pay_pal_environment_type.PayPalEnvironmentType"
    """<p>The PayPal environment that the REST app belongs to.</p> <ul> <li> <p> <code>LIVE</code> - The PayPal production environment.</p> </li> <li> <p> <code>SANDBOX</code> - The PayPal sandbox environment, for testing.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: PayPalConfigurationInput) -> dict:
    out: dict = {}
    out["clientId"] = value["client_id"]
    out["clientSecret"] = value.get("client_secret", "")
    if "client_secret_source" in value:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["clientSecretSource"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.serialize_json(
                value["client_secret_source"]
            )
        )
    if "client_secret_config" in value:
        import capo_bedrock_agentcore_control.types.secret_reference

        out["clientSecretConfig"] = (
            capo_bedrock_agentcore_control.types.secret_reference.serialize_json(
                value["client_secret_config"]
            )
        )
    import capo_bedrock_agentcore_control.types.pay_pal_environment_type

    out["environment"] = (
        capo_bedrock_agentcore_control.types.pay_pal_environment_type.serialize_json(
            value["environment"]
        )
    )
    return out


def deserialize_json(data: dict) -> PayPalConfigurationInput:
    out: PayPalConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("clientId") is not None:
        out["client_id"] = data["clientId"]
    else:
        out["client_id"] = ""
    if data.get("clientSecret") is not None:
        out["client_secret"] = data["clientSecret"]
    else:
        out["client_secret"] = ""
    if data.get("clientSecretSource") is not None:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["client_secret_source"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.deserialize_json(
                data["clientSecretSource"]
            )
        )
    if data.get("clientSecretConfig") is not None:
        import capo_bedrock_agentcore_control.types.secret_reference

        out["client_secret_config"] = (
            capo_bedrock_agentcore_control.types.secret_reference.deserialize_json(
                data["clientSecretConfig"]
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


def redact_sensitive(value: PayPalConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_secret" in value:
        out["client_secret"] = "*** Sensitive Data Redacted ***"
    return out
