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
def _serialize_json(value: PutDiscoveryConfigurationRequest) -> dict:
    out: dict = {}
    if "discovery_sources" in value:
        import capo_apiportal.types.non_empty_discovery_source_list

        out["discoverySources"] = (
            capo_apiportal.types.non_empty_discovery_source_list._serialize_json(
                value["discovery_sources"]
            )
        )
    if "excluded_resources" in value:
        import capo_apiportal.types.resource_arn_list

        out["excludedResources"] = (
            capo_apiportal.types.resource_arn_list._serialize_json(
                value["excluded_resources"]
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
