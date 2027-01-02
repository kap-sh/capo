"""Generated from Smithy shape ``com.amazonaws.securityhub#CspmProviderConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_securityhub.errors import SerializationError
from capo_securityhub.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securityhub.types.azure_provider_configuration
    import capo_securityhub.types.gcp_provider_configuration


class CspmProviderConfigurationAzureMember(TypedDict, closed=True):
    Azure: (
        "capo_securityhub.types.azure_provider_configuration.AzureProviderConfiguration"
    )


class CspmProviderConfigurationGCPMember(TypedDict, closed=True):
    GCP: "capo_securityhub.types.gcp_provider_configuration.GcpProviderConfiguration"


CspmProviderConfiguration: TypeAlias = (
    CspmProviderConfigurationAzureMember
    | CspmProviderConfigurationGCPMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CspmProviderConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CspmProviderConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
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
        raise SerializationError("CspmProviderConfiguration: no variant present")
