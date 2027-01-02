"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#DescriptorSourceFromUrl``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.descriptor_source_url
    import capo_agent_registry_control.types.registry_record_credential_provider_configuration_list


class DescriptorSourceFromUrl(TypedDict, closed=True):
    url: "capo_agent_registry_control.types.descriptor_source_url.DescriptorSourceUrl"
    """<p>The URL from which the descriptor content is retrieved. For an agent skill source, specify an <code>s3://</code> URL of an object in a bucket in the same Amazon Web Services Region as the registry. For a GitHub skill source, specify a GitHub folder URL in the form <code>https://host/owner/repo/tree/branch-or-tag/path</code>. Other descriptor sources use <code>https://</code> URLs.</p>"""
    credential_provider_configurations: NotRequired[
        "capo_agent_registry_control.types.registry_record_credential_provider_configuration_list.RegistryRecordCredentialProviderConfigurationList"
    ]
    """<p>The credential providers used to authenticate when fetching descriptor content from the source URL.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescriptorSourceFromUrl) -> dict:
    out: dict = {}
    out["url"] = value["url"]
    if "credential_provider_configurations" in value:
        import capo_agent_registry_control.types.registry_record_credential_provider_configuration_list

        out["credentialProviderConfigurations"] = (
            capo_agent_registry_control.types.registry_record_credential_provider_configuration_list._serialize_json(
                value["credential_provider_configurations"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DescriptorSourceFromUrl:
    out: DescriptorSourceFromUrl = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    else:
        out["url"] = ""
    if data.get("credentialProviderConfigurations") is not None:
        import capo_agent_registry_control.types.registry_record_credential_provider_configuration_list

        out["credential_provider_configurations"] = (
            capo_agent_registry_control.types.registry_record_credential_provider_configuration_list._deserialize_json(
                data["credentialProviderConfigurations"]
            )
        )
    return out


def _redact_sensitive(value: DescriptorSourceFromUrl) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "credential_provider_configurations" in value:
        import capo_agent_registry_control.types.registry_record_credential_provider_configuration_list

        out["credential_provider_configurations"] = (
            capo_agent_registry_control.types.registry_record_credential_provider_configuration_list._redact_sensitive(
                value["credential_provider_configurations"]
            )
        )
    return out
