"""Generated from Smithy shape ``com.amazonaws.apiportal#OrganizationDiscoveryFilters``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_apiportal.errors import DeserializationError, SerializationError
from capo_apiportal.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_exclusion_filters
    import capo_apiportal.types.discovery_inclusion_filters


class OrganizationDiscoveryFiltersExclusionFiltersMember(TypedDict, closed=True):
    exclusionFilters: (
        "capo_apiportal.types.discovery_exclusion_filters.DiscoveryExclusionFilters"
    )


class OrganizationDiscoveryFiltersInclusionFiltersMember(TypedDict, closed=True):
    inclusionFilters: (
        "capo_apiportal.types.discovery_inclusion_filters.DiscoveryInclusionFilters"
    )


OrganizationDiscoveryFilters: TypeAlias = (
    OrganizationDiscoveryFiltersExclusionFiltersMember
    | OrganizationDiscoveryFiltersInclusionFiltersMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: OrganizationDiscoveryFilters) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OrganizationDiscoveryFilters: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "exclusionFilters" in value:
        import capo_apiportal.types.discovery_exclusion_filters

        return {
            "exclusionFilters": capo_apiportal.types.discovery_exclusion_filters._serialize_json(
                value["exclusionFilters"]
            )
        }
    elif "inclusionFilters" in value:
        import capo_apiportal.types.discovery_inclusion_filters

        return {
            "inclusionFilters": capo_apiportal.types.discovery_inclusion_filters._serialize_json(
                value["inclusionFilters"]
            )
        }
    else:
        raise SerializationError("OrganizationDiscoveryFilters: no variant present")


def _deserialize_json(data: dict) -> OrganizationDiscoveryFilters:
    if data.get("exclusionFilters") is not None:
        import capo_apiportal.types.discovery_exclusion_filters

        return {
            "exclusionFilters": capo_apiportal.types.discovery_exclusion_filters._deserialize_json(
                data["exclusionFilters"]
            )
        }
    elif data.get("inclusionFilters") is not None:
        import capo_apiportal.types.discovery_inclusion_filters

        return {
            "inclusionFilters": capo_apiportal.types.discovery_inclusion_filters._deserialize_json(
                data["inclusionFilters"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "OrganizationDiscoveryFilters: no recognized variant key"
        )
