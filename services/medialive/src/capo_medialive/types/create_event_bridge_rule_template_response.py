"""Generated from Smithy shape ``com.amazonaws.medialive#CreateEventBridgeRuleTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_event_bridge_rule_template_target
    import capo_medialive.types.__string_min0_max1024
    import capo_medialive.types.__string_min1_max255_pattern_s
    import capo_medialive.types.__string_min7_max11_pattern_aws097
    import capo_medialive.types.__string_pattern_arn_medialive_eventbridge_rule_template
    import capo_medialive.types.__timestamp_iso8601
    import capo_medialive.types.event_bridge_rule_template_event_type
    import capo_medialive.types.tag_map


class CreateEventBridgeRuleTemplateResponse(TypedDict, closed=True):
    arn: NotRequired[
        "capo_medialive.types.__string_pattern_arn_medialive_eventbridge_rule_template.__stringPatternArnMedialiveEventbridgeRuleTemplate"
    ]
    """An eventbridge rule template's ARN (Amazon Resource Name)"""
    created_at: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    description: NotRequired[
        "capo_medialive.types.__string_min0_max1024.__stringMin0Max1024"
    ]
    """A resource's optional description."""
    event_targets: NotRequired[
        "capo_medialive.types.__list_of_event_bridge_rule_template_target.__listOfEventBridgeRuleTemplateTarget"
    ]
    event_type: NotRequired[
        "capo_medialive.types.event_bridge_rule_template_event_type.EventBridgeRuleTemplateEventType"
    ]
    group_id: NotRequired[
        "capo_medialive.types.__string_min7_max11_pattern_aws097.__stringMin7Max11PatternAws097"
    ]
    """An eventbridge rule template group's id. AWS provided template groups have ids that start with `aws-`"""
    id: NotRequired[
        "capo_medialive.types.__string_min7_max11_pattern_aws097.__stringMin7Max11PatternAws097"
    ]
    """An eventbridge rule template's id. AWS provided templates have ids that start with `aws-`"""
    modified_at: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    name: NotRequired[
        "capo_medialive.types.__string_min1_max255_pattern_s.__stringMin1Max255PatternS"
    ]
    """A resource's name. Names must be unique within the scope of a resource type in a specific region."""
    tags: NotRequired["capo_medialive.types.tag_map.TagMap"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateEventBridgeRuleTemplateResponse:
    out: CreateEventBridgeRuleTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdAt") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["created_at"] = capo_medialive.types.__timestamp_iso8601._deserialize_json(
            data["createdAt"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("eventTargets") is not None:
        import capo_medialive.types.__list_of_event_bridge_rule_template_target

        out["event_targets"] = (
            capo_medialive.types.__list_of_event_bridge_rule_template_target._deserialize_json(
                data["eventTargets"]
            )
        )
    if data.get("eventType") is not None:
        import capo_medialive.types.event_bridge_rule_template_event_type

        out["event_type"] = (
            capo_medialive.types.event_bridge_rule_template_event_type._deserialize_json(
                data["eventType"]
            )
        )
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("modifiedAt") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["modified_at"] = capo_medialive.types.__timestamp_iso8601._deserialize_json(
            data["modifiedAt"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("tags") is not None:
        import capo_medialive.types.tag_map

        out["tags"] = capo_medialive.types.tag_map._deserialize_json(data["tags"])
    return out
