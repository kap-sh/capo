"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryRecordCredentialProviderConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.registry_record_credential_provider_type
    import capo_agent_registry_control.types.registry_record_credential_provider_union


class RegistryRecordCredentialProviderConfiguration(TypedDict, closed=True):
    credential_provider_type: "capo_agent_registry_control.types.registry_record_credential_provider_type.RegistryRecordCredentialProviderType"
    """<p>The type of credential provider.</p>"""
    credential_provider: "capo_agent_registry_control.types.registry_record_credential_provider_union.RegistryRecordCredentialProviderUnion"
    """<p>The credential provider details corresponding to the specified credential provider type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordCredentialProviderConfiguration) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.registry_record_credential_provider_type

    out["credentialProviderType"] = (
        capo_agent_registry_control.types.registry_record_credential_provider_type._serialize_json(
            value["credential_provider_type"]
        )
    )
    import capo_agent_registry_control.types.registry_record_credential_provider_union

    out["credentialProvider"] = (
        capo_agent_registry_control.types.registry_record_credential_provider_union._serialize_json(
            value["credential_provider"]
        )
    )
    return out


def _deserialize_json(data: dict) -> RegistryRecordCredentialProviderConfiguration:
    out: RegistryRecordCredentialProviderConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderType") is not None:
        import capo_agent_registry_control.types.registry_record_credential_provider_type

        out["credential_provider_type"] = (
            capo_agent_registry_control.types.registry_record_credential_provider_type._deserialize_json(
                data["credentialProviderType"]
            )
        )
    else:
        import typing

        out["credential_provider_type"] = typing.cast(
            "capo_agent_registry_control.types.registry_record_credential_provider_type.RegistryRecordCredentialProviderType",
            "",
        )
    if data.get("credentialProvider") is not None:
        import capo_agent_registry_control.types.registry_record_credential_provider_union

        out["credential_provider"] = (
            capo_agent_registry_control.types.registry_record_credential_provider_union._deserialize_json(
                data["credentialProvider"]
            )
        )
    else:
        out["credential_provider"] = {"$unknown": {"name": ""}}
    return out


def _redact_sensitive(
    value: RegistryRecordCredentialProviderConfiguration,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "credential_provider" in value:
        import capo_agent_registry_control.types.registry_record_credential_provider_union

        out["credential_provider"] = (
            capo_agent_registry_control.types.registry_record_credential_provider_union._redact_sensitive(
                value["credential_provider"]
            )
        )
    return out
