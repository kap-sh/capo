"""Generated from Smithy shape ``com.amazonaws.securityhub#ProviderConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_securityhub.errors import SerializationError
from capo_securityhub.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securityhub.types.azure_provider_configuration
    import capo_securityhub.types.gcp_provider_configuration
    import capo_securityhub.types.jira_cloud_provider_configuration
    import capo_securityhub.types.service_now_provider_configuration


class ProviderConfigurationJiraCloudMember(TypedDict, closed=True):
    JiraCloud: "capo_securityhub.types.jira_cloud_provider_configuration.JiraCloudProviderConfiguration"


class ProviderConfigurationServiceNowMember(TypedDict, closed=True):
    ServiceNow: "capo_securityhub.types.service_now_provider_configuration.ServiceNowProviderConfiguration"


class ProviderConfigurationAzureMember(TypedDict, closed=True):
    Azure: (
        "capo_securityhub.types.azure_provider_configuration.AzureProviderConfiguration"
    )


class ProviderConfigurationGCPMember(TypedDict, closed=True):
    GCP: "capo_securityhub.types.gcp_provider_configuration.GcpProviderConfiguration"


ProviderConfiguration: TypeAlias = (
    ProviderConfigurationJiraCloudMember
    | ProviderConfigurationServiceNowMember
    | ProviderConfigurationAzureMember
    | ProviderConfigurationGCPMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ProviderConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ProviderConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "JiraCloud" in value:
        import capo_securityhub.types.jira_cloud_provider_configuration

        return {
            "JiraCloud": capo_securityhub.types.jira_cloud_provider_configuration._serialize_json(
                value["JiraCloud"]
            )
        }
    elif "ServiceNow" in value:
        import capo_securityhub.types.service_now_provider_configuration

        return {
            "ServiceNow": capo_securityhub.types.service_now_provider_configuration._serialize_json(
                value["ServiceNow"]
            )
        }
    elif "Azure" in value:
        import capo_securityhub.types.azure_provider_configuration

        return {
            "Azure": capo_securityhub.types.azure_provider_configuration._serialize_json(
                value["Azure"]
            )
        }
    elif "GCP" in value:
        import capo_securityhub.types.gcp_provider_configuration

        return {
            "GCP": capo_securityhub.types.gcp_provider_configuration._serialize_json(
                value["GCP"]
            )
        }
    else:
        raise SerializationError("ProviderConfiguration: no variant present")
