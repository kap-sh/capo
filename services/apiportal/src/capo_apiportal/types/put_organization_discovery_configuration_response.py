"""Generated from Smithy shape ``com.amazonaws.apiportal#PutOrganizationDiscoveryConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apiportal.types.organization_discovery_configuration_data
    import capo_apiportal.types.tags


class PutOrganizationDiscoveryConfigurationResponse(TypedDict, closed=True):
    discovery_configuration: "capo_apiportal.types.organization_discovery_configuration_data.OrganizationDiscoveryConfigurationData"
    """The discovery configuration for the organization."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def serialize_json(value: PutOrganizationDiscoveryConfigurationResponse) -> dict:
    out: dict = {}
    import capo_apiportal.types.organization_discovery_configuration_data

    out["discoveryConfiguration"] = (
        capo_apiportal.types.organization_discovery_configuration_data.serialize_json(
            value["discovery_configuration"]
        )
    )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> PutOrganizationDiscoveryConfigurationResponse:
    out: PutOrganizationDiscoveryConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("discoveryConfiguration") is not None:
        import capo_apiportal.types.organization_discovery_configuration_data

        out["discovery_configuration"] = (
            capo_apiportal.types.organization_discovery_configuration_data.deserialize_json(
                data["discoveryConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "PutOrganizationDiscoveryConfigurationResponse.discovery_configuration required"
        )
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    return out
