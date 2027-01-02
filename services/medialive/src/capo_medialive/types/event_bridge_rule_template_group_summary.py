"""Generated from Smithy shape ``com.amazonaws.medialive#EventBridgeRuleTemplateGroupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer
    import capo_medialive.types.__string_min0_max1024
    import capo_medialive.types.__string_min1_max255_pattern_s
    import capo_medialive.types.__string_min7_max11_pattern_aws097
    import capo_medialive.types.__string_pattern_arn_medialive_eventbridge_rule_template_group
    import capo_medialive.types.__timestamp_iso8601
    import capo_medialive.types.tag_map


class EventBridgeRuleTemplateGroupSummary(TypedDict, closed=True):
    arn: NotRequired[
        "capo_medialive.types.__string_pattern_arn_medialive_eventbridge_rule_template_group.__stringPatternArnMedialiveEventbridgeRuleTemplateGroup"
    ]
    """An eventbridge rule template group's ARN (Amazon Resource Name)"""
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
    """An eventbridge rule template group's id. AWS provided template groups have ids that start with `aws-`"""
    modified_at: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    name: NotRequired[
        "capo_medialive.types.__string_min1_max255_pattern_s.__stringMin1Max255PatternS"
    ]
    """A resource's name. Names must be unique within the scope of a resource type in a specific region."""
    tags: NotRequired["capo_medialive.types.tag_map.TagMap"]
    template_count: NotRequired["capo_medialive.types.__integer.__integer"]
    """The number of templates in a group."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventBridgeRuleTemplateGroupSummary:
    out: EventBridgeRuleTemplateGroupSummary = {}  # type: ignore[typeddict-item]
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
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("tags") is not None:
        import capo_medialive.types.tag_map

        out["tags"] = capo_medialive.types.tag_map._deserialize_json(data["tags"])
    if data.get("templateCount") is not None:
        out["template_count"] = data["templateCount"]
    return out
