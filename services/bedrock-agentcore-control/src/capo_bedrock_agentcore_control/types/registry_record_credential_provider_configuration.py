"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#RegistryRecordCredentialProviderConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.registry_record_credential_provider_type
    import capo_bedrock_agentcore_control.types.registry_record_credential_provider_union


class RegistryRecordCredentialProviderConfiguration(TypedDict, closed=True):
    credential_provider_type: "capo_bedrock_agentcore_control.types.registry_record_credential_provider_type.RegistryRecordCredentialProviderType"
    """<p>The type of credential provider.</p> <ul> <li> <p> <code>OAUTH</code> - OAuth-based authentication.</p> </li> <li> <p> <code>IAM</code> - Amazon Web Services IAM-based authentication using SigV4 signing.</p> </li> </ul>"""
    credential_provider: "capo_bedrock_agentcore_control.types.registry_record_credential_provider_union.RegistryRecordCredentialProviderUnion"
    """<p>The credential provider configuration details. The structure depends on the <code>credentialProviderType</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordCredentialProviderConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.registry_record_credential_provider_type

    out["credentialProviderType"] = (
        capo_bedrock_agentcore_control.types.registry_record_credential_provider_type._serialize_json(
            value["credential_provider_type"]
        )
    )
    import capo_bedrock_agentcore_control.types.registry_record_credential_provider_union

    out["credentialProvider"] = (
        capo_bedrock_agentcore_control.types.registry_record_credential_provider_union._serialize_json(
            value["credential_provider"]
        )
    )
    return out


def _deserialize_json(data: dict) -> RegistryRecordCredentialProviderConfiguration:
    out: RegistryRecordCredentialProviderConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderType") is not None:
        import capo_bedrock_agentcore_control.types.registry_record_credential_provider_type

        out["credential_provider_type"] = (
            capo_bedrock_agentcore_control.types.registry_record_credential_provider_type._deserialize_json(
                data["credentialProviderType"]
            )
        )
    else:
        import typing

        out["credential_provider_type"] = typing.cast(
            "capo_bedrock_agentcore_control.types.registry_record_credential_provider_type.RegistryRecordCredentialProviderType",
            "",
        )
    if data.get("credentialProvider") is not None:
        import capo_bedrock_agentcore_control.types.registry_record_credential_provider_union

        out["credential_provider"] = (
            capo_bedrock_agentcore_control.types.registry_record_credential_provider_union._deserialize_json(
                data["credentialProvider"]
            )
        )
    else:
        out["credential_provider"] = {"$unknown": {"name": ""}}
    return out
