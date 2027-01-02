"""Generated from Smithy shape ``com.amazonaws.apiportal#PutDiscoveryConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_configuration_data
    import capo_apiportal.types.tags


class PutDiscoveryConfigurationResponse(TypedDict, closed=True):
    discovery_configuration: (
        "capo_apiportal.types.discovery_configuration_data.DiscoveryConfigurationData"
    )
    """The discovery configuration for the account."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutDiscoveryConfigurationResponse:
    out: PutDiscoveryConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("discoveryConfiguration") is not None:
        import capo_apiportal.types.discovery_configuration_data

        out["discovery_configuration"] = (
            capo_apiportal.types.discovery_configuration_data._deserialize_json(
                data["discoveryConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "PutDiscoveryConfigurationResponse.discovery_configuration required"
        )
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags._deserialize_json(data["tags"])
    return out
