"""Generated from Smithy shape ``com.amazonaws.medialive#CreateSignalMapRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string_pattern_s
    import capo_medialive.types.__string_min0_max1024
    import capo_medialive.types.__string_min1_max255_pattern_s
    import capo_medialive.types.__string_min1_max256_pattern_s
    import capo_medialive.types.__string_min1_max2048
    import capo_medialive.types.tag_map


class CreateSignalMapRequest(TypedDict, closed=True):
    cloud_watch_alarm_template_group_identifiers: NotRequired[
        "capo_medialive.types.__list_of__string_pattern_s.__listOf__stringPatternS"
    ]
    description: NotRequired[
        "capo_medialive.types.__string_min0_max1024.__stringMin0Max1024"
    ]
    """A resource's optional description."""
    discovery_entry_point_arn: NotRequired[
        "capo_medialive.types.__string_min1_max2048.__stringMin1Max2048"
    ]
    """A top-level supported AWS resource ARN to discovery a signal map from."""
    event_bridge_rule_template_group_identifiers: NotRequired[
        "capo_medialive.types.__list_of__string_pattern_s.__listOf__stringPatternS"
    ]
    name: NotRequired[
        "capo_medialive.types.__string_min1_max255_pattern_s.__stringMin1Max255PatternS"
    ]
    """A resource's name. Names must be unique within the scope of a resource type in a specific region."""
    tags: NotRequired["capo_medialive.types.tag_map.TagMap"]
    request_id: NotRequired[
        "capo_medialive.types.__string_min1_max256_pattern_s.__stringMin1Max256PatternS"
    ]
    """An ID that you assign to a create request. This ID ensures idempotency when creating resources."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSignalMapRequest) -> dict:
    out: dict = {}
    if "cloud_watch_alarm_template_group_identifiers" in value:
        import capo_medialive.types.__list_of__string_pattern_s

        out["cloudWatchAlarmTemplateGroupIdentifiers"] = (
            capo_medialive.types.__list_of__string_pattern_s._serialize_json(
                value["cloud_watch_alarm_template_group_identifiers"]
            )
        )
    if "description" in value:
        out["description"] = value["description"]
    if "discovery_entry_point_arn" in value:
        out["discoveryEntryPointArn"] = value["discovery_entry_point_arn"]
    if "event_bridge_rule_template_group_identifiers" in value:
        import capo_medialive.types.__list_of__string_pattern_s

        out["eventBridgeRuleTemplateGroupIdentifiers"] = (
            capo_medialive.types.__list_of__string_pattern_s._serialize_json(
                value["event_bridge_rule_template_group_identifiers"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    if "tags" in value:
        import capo_medialive.types.tag_map

        out["tags"] = capo_medialive.types.tag_map._serialize_json(value["tags"])
    if "request_id" in value:
        out["requestId"] = value["request_id"]
    return out
