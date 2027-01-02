"""Generated from Smithy shape ``com.amazonaws.apiportal#PutOrganizationDiscoveryConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_exclusion_filters
    import capo_apiportal.types.discovery_feature_list
    import capo_apiportal.types.non_empty_discovery_source_list
    import capo_apiportal.types.organization_discovery_filters
    import capo_apiportal.types.tags


class PutOrganizationDiscoveryConfigurationRequest(TypedDict, closed=True):
    discovery_sources: NotRequired[
        "capo_apiportal.types.non_empty_discovery_source_list.NonEmptyDiscoverySourceList"
    ]
    """The sources to discover APIs from. Omitting it removes all sources, which stops discovery for this configuration."""
    exclusion_filters: NotRequired[
        "capo_apiportal.types.discovery_exclusion_filters.DiscoveryExclusionFilters"
    ]
    """Exclusion filters for organization-scoped discovery. @deprecated. Remove this once client (Console) moves to discoveryFilters"""
    discovery_filters: NotRequired[
        "capo_apiportal.types.organization_discovery_filters.OrganizationDiscoveryFilters"
    ]
    """The accounts or organizational units to include in or exclude from discovery."""
    features: NotRequired[
        "capo_apiportal.types.discovery_feature_list.DiscoveryFeatureList"
    ]
    """Optional capabilities to enable. Omitting it disables all of them, as with the other fields."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def _serialize_json(value: PutOrganizationDiscoveryConfigurationRequest) -> dict:
    out: dict = {}
    if "discovery_sources" in value:
        import capo_apiportal.types.non_empty_discovery_source_list

        out["discoverySources"] = (
            capo_apiportal.types.non_empty_discovery_source_list._serialize_json(
                value["discovery_sources"]
            )
        )
    if "exclusion_filters" in value:
        import capo_apiportal.types.discovery_exclusion_filters

        out["exclusionFilters"] = (
            capo_apiportal.types.discovery_exclusion_filters._serialize_json(
                value["exclusion_filters"]
            )
        )
    if "discovery_filters" in value:
        import capo_apiportal.types.organization_discovery_filters

        out["discoveryFilters"] = (
            capo_apiportal.types.organization_discovery_filters._serialize_json(
                value["discovery_filters"]
            )
        )
    if "features" in value:
        import capo_apiportal.types.discovery_feature_list

        out["features"] = capo_apiportal.types.discovery_feature_list._serialize_json(
            value["features"]
        )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags._serialize_json(value["tags"])
    return out
