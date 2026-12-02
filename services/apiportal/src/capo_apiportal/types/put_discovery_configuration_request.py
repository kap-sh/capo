"""Generated from Smithy shape ``com.amazonaws.apiportal#PutDiscoveryConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_feature_list
    import capo_apiportal.types.non_empty_discovery_source_list
    import capo_apiportal.types.resource_arn_list
    import capo_apiportal.types.tags


class PutDiscoveryConfigurationRequest(TypedDict, closed=True):
    discovery_sources: NotRequired[
        "capo_apiportal.types.non_empty_discovery_source_list.NonEmptyDiscoverySourceList"
    ]
    """The sources to discover APIs from. Omitting it removes all sources, which stops discovery for this configuration."""
    excluded_resources: NotRequired[
        "capo_apiportal.types.resource_arn_list.ResourceArnList"
    ]
    """The ARNs of resources to leave out of discovery, up to 50."""
    features: NotRequired[
        "capo_apiportal.types.discovery_feature_list.DiscoveryFeatureList"
    ]
    """Optional capabilities to enable. Omitting it disables all of them, as with the other fields."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def serialize_json(value: PutDiscoveryConfigurationRequest) -> dict:
    out: dict = {}
    if "discovery_sources" in value:
        import capo_apiportal.types.non_empty_discovery_source_list

        out["discoverySources"] = (
            capo_apiportal.types.non_empty_discovery_source_list.serialize_json(
                value["discovery_sources"]
            )
        )
    if "excluded_resources" in value:
        import capo_apiportal.types.resource_arn_list

        out["excludedResources"] = (
            capo_apiportal.types.resource_arn_list.serialize_json(
                value["excluded_resources"]
            )
        )
    if "features" in value:
        import capo_apiportal.types.discovery_feature_list

        out["features"] = capo_apiportal.types.discovery_feature_list.serialize_json(
            value["features"]
        )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> PutDiscoveryConfigurationRequest:
    out: PutDiscoveryConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("discoverySources") is not None:
        import capo_apiportal.types.non_empty_discovery_source_list

        out["discovery_sources"] = (
            capo_apiportal.types.non_empty_discovery_source_list.deserialize_json(
                data["discoverySources"]
            )
        )
    if data.get("excludedResources") is not None:
        import capo_apiportal.types.resource_arn_list

        out["excluded_resources"] = (
            capo_apiportal.types.resource_arn_list.deserialize_json(
                data["excludedResources"]
            )
        )
    if data.get("features") is not None:
        import capo_apiportal.types.discovery_feature_list

        out["features"] = capo_apiportal.types.discovery_feature_list.deserialize_json(
            data["features"]
        )
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    return out
