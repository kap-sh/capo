"""Generated from Smithy shape ``com.amazonaws.medialive#SignalMapSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string_min0_max1024
    import capo_medialive.types.__string_min1_max255_pattern_s
    import capo_medialive.types.__string_min7_max11_pattern_aws097
    import capo_medialive.types.__string_pattern_arn_medialive_signal_map
    import capo_medialive.types.__timestamp_iso8601
    import capo_medialive.types.signal_map_monitor_deployment_status
    import capo_medialive.types.signal_map_status
    import capo_medialive.types.tag_map


class SignalMapSummary(TypedDict, closed=True):
    arn: NotRequired[
        "capo_medialive.types.__string_pattern_arn_medialive_signal_map.__stringPatternArnMedialiveSignalMap"
    ]
    """A signal map's ARN (Amazon Resource Name)"""
    created_at: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    description: NotRequired[
        "capo_medialive.types.__string_min0_max1024.__stringMin0Max1024"
    ]
    """A resource's optional description."""
    id: NotRequired[
        "capo_medialive.types.__string_min7_max11_pattern_aws097.__stringMin7Max11PatternAws097"
    ]
    """A signal map's id."""
    modified_at: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    monitor_deployment_status: NotRequired[
        "capo_medialive.types.signal_map_monitor_deployment_status.SignalMapMonitorDeploymentStatus"
    ]
    name: NotRequired[
        "capo_medialive.types.__string_min1_max255_pattern_s.__stringMin1Max255PatternS"
    ]
    """A resource's name. Names must be unique within the scope of a resource type in a specific region."""
    status: NotRequired["capo_medialive.types.signal_map_status.SignalMapStatus"]
    tags: NotRequired["capo_medialive.types.tag_map.TagMap"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SignalMapSummary:
    out: SignalMapSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdAt") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["created_at"] = capo_medialive.types.__timestamp_iso8601._deserialize_json(
            data["createdAt"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("modifiedAt") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["modified_at"] = capo_medialive.types.__timestamp_iso8601._deserialize_json(
            data["modifiedAt"]
        )
    if data.get("monitorDeploymentStatus") is not None:
        import capo_medialive.types.signal_map_monitor_deployment_status

        out["monitor_deployment_status"] = (
            capo_medialive.types.signal_map_monitor_deployment_status._deserialize_json(
                data["monitorDeploymentStatus"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        import capo_medialive.types.signal_map_status

        out["status"] = capo_medialive.types.signal_map_status._deserialize_json(
            data["status"]
        )
    if data.get("tags") is not None:
        import capo_medialive.types.tag_map

        out["tags"] = capo_medialive.types.tag_map._deserialize_json(data["tags"])
    return out
