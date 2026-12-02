"""Generated from Smithy shape ``com.amazonaws.apiportal#OrganizationDiscoveryConfigurationData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.discovery_configuration_status
    import capo_apiportal.types.discovery_exclusion_filters
    import capo_apiportal.types.discovery_feature_list
    import capo_apiportal.types.discovery_source_list
    import capo_apiportal.types.org_discovery_configuration_arn
    import capo_apiportal.types.organization_discovery_filters


class OrganizationDiscoveryConfigurationData(TypedDict, closed=True):
    arn: "capo_apiportal.types.org_discovery_configuration_arn.OrgDiscoveryConfigurationArn"
    """The ARN of the organization discovery configuration."""
    status: NotRequired[
        "capo_apiportal.types.discovery_configuration_status.DiscoveryConfigurationStatus"
    ]
    """The current status of the discovery configuration."""
    discovery_sources: NotRequired[
        "capo_apiportal.types.discovery_source_list.DiscoverySourceList"
    ]
    """The sources APIs are discovered from."""
    exclusion_filters: NotRequired[
        "capo_apiportal.types.discovery_exclusion_filters.DiscoveryExclusionFilters"
    ]
    """Exclusion filters for organization-scoped discovery. @deprecated. Remove this once client (Console) moves to discoveryFilters"""
    discovery_filters: NotRequired[
        "capo_apiportal.types.organization_discovery_filters.OrganizationDiscoveryFilters"
    ]
    """The accounts or organizational units included in or excluded from discovery."""
    features: NotRequired[
        "capo_apiportal.types.discovery_feature_list.DiscoveryFeatureList"
    ]
    """Optional capabilities enabled for this configuration. Absent when none are."""
    created_at: NotRequired["datetime.datetime"]
    """When the resource was created."""
    updated_at: NotRequired["datetime.datetime"]
    """When the resource was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: OrganizationDiscoveryConfigurationData) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    if "status" in value:
        import capo_apiportal.types.discovery_configuration_status

        out["status"] = (
            capo_apiportal.types.discovery_configuration_status.serialize_json(
                value["status"]
            )
        )
    if "discovery_sources" in value:
        import capo_apiportal.types.discovery_source_list

        out["discoverySources"] = (
            capo_apiportal.types.discovery_source_list.serialize_json(
                value["discovery_sources"]
            )
        )
    if "exclusion_filters" in value:
        import capo_apiportal.types.discovery_exclusion_filters

        out["exclusionFilters"] = (
            capo_apiportal.types.discovery_exclusion_filters.serialize_json(
                value["exclusion_filters"]
            )
        )
    if "discovery_filters" in value:
        import capo_apiportal.types.organization_discovery_filters

        out["discoveryFilters"] = (
            capo_apiportal.types.organization_discovery_filters.serialize_json(
                value["discovery_filters"]
            )
        )
    if "features" in value:
        import capo_apiportal.types.discovery_feature_list

        out["features"] = capo_apiportal.types.discovery_feature_list.serialize_json(
            value["features"]
        )
    if "created_at" in value:
        import capo_apiportal.types._prelude.timestamp

        out["createdAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_apiportal.types._prelude.timestamp

        out["updatedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> OrganizationDiscoveryConfigurationData:
    out: OrganizationDiscoveryConfigurationData = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("status") is not None:
        import capo_apiportal.types.discovery_configuration_status

        out["status"] = (
            capo_apiportal.types.discovery_configuration_status.deserialize_json(
                data["status"]
            )
        )
    if data.get("discoverySources") is not None:
        import capo_apiportal.types.discovery_source_list

        out["discovery_sources"] = (
            capo_apiportal.types.discovery_source_list.deserialize_json(
                data["discoverySources"]
            )
        )
    if data.get("exclusionFilters") is not None:
        import capo_apiportal.types.discovery_exclusion_filters

        out["exclusion_filters"] = (
            capo_apiportal.types.discovery_exclusion_filters.deserialize_json(
                data["exclusionFilters"]
            )
        )
    if data.get("discoveryFilters") is not None:
        import capo_apiportal.types.organization_discovery_filters

        out["discovery_filters"] = (
            capo_apiportal.types.organization_discovery_filters.deserialize_json(
                data["discoveryFilters"]
            )
        )
    if data.get("features") is not None:
        import capo_apiportal.types.discovery_feature_list

        out["features"] = capo_apiportal.types.discovery_feature_list.deserialize_json(
            data["features"]
        )
    if data.get("createdAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["created_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["updatedAt"]
        )
    return out
