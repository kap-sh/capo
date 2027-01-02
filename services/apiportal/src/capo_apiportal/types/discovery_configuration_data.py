"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoveryConfigurationData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.discovery_configuration_arn
    import capo_apiportal.types.discovery_configuration_status
    import capo_apiportal.types.discovery_feature_list
    import capo_apiportal.types.discovery_source_list
    import capo_apiportal.types.resource_arn_list


class DiscoveryConfigurationData(TypedDict, closed=True):
    arn: "capo_apiportal.types.discovery_configuration_arn.DiscoveryConfigurationArn"
    """The ARN of the discovery configuration."""
    status: NotRequired[
        "capo_apiportal.types.discovery_configuration_status.DiscoveryConfigurationStatus"
    ]
    """The current status of the discovery configuration."""
    discovery_sources: NotRequired[
        "capo_apiportal.types.discovery_source_list.DiscoverySourceList"
    ]
    """The sources APIs are discovered from."""
    excluded_resources: NotRequired[
        "capo_apiportal.types.resource_arn_list.ResourceArnList"
    ]
    """The ARNs of resources left out of discovery."""
    features: NotRequired[
        "capo_apiportal.types.discovery_feature_list.DiscoveryFeatureList"
    ]
    """Optional capabilities enabled for this configuration. Absent when none are."""
    created_at: NotRequired["datetime.datetime"]
    """When the resource was created."""
    updated_at: NotRequired["datetime.datetime"]
    """When the resource was last updated."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DiscoveryConfigurationData:
    out: DiscoveryConfigurationData = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("status") is not None:
        import capo_apiportal.types.discovery_configuration_status

        out["status"] = (
            capo_apiportal.types.discovery_configuration_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("discoverySources") is not None:
        import capo_apiportal.types.discovery_source_list

        out["discovery_sources"] = (
            capo_apiportal.types.discovery_source_list._deserialize_json(
                data["discoverySources"]
            )
        )
    if data.get("excludedResources") is not None:
        import capo_apiportal.types.resource_arn_list

        out["excluded_resources"] = (
            capo_apiportal.types.resource_arn_list._deserialize_json(
                data["excludedResources"]
            )
        )
    if data.get("features") is not None:
        import capo_apiportal.types.discovery_feature_list

        out["features"] = capo_apiportal.types.discovery_feature_list._deserialize_json(
            data["features"]
        )
    if data.get("createdAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["created_at"] = capo_apiportal.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp._deserialize_json(
            data["updatedAt"]
        )
    return out
