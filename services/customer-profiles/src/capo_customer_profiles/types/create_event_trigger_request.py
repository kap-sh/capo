"""Generated from Smithy shape ``com.amazonaws.customerprofiles#CreateEventTriggerRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.event_trigger_conditions
    import capo_customer_profiles.types.event_trigger_limits
    import capo_customer_profiles.types.intent_filter_definition
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.sensitive_text
    import capo_customer_profiles.types.tag_map
    import capo_customer_profiles.types.type_name


class CreateEventTriggerRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    event_trigger_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the event trigger.</p>"""
    object_type_name: "capo_customer_profiles.types.type_name.typeName"
    """<p>The unique name of the object type.</p>"""
    description: NotRequired[
        "capo_customer_profiles.types.sensitive_text.sensitiveText"
    ]
    """<p>The description of the event trigger.</p>"""
    event_trigger_conditions: (
        "capo_customer_profiles.types.event_trigger_conditions.EventTriggerConditions"
    )
    """<p>A list of conditions that determine when an event should trigger the destination.</p>"""
    segment_filter: NotRequired["capo_customer_profiles.types.name.name"]
    """<p>The destination is triggered only for profiles that meet the criteria of a segment definition.</p>"""
    intent_filter_definition: NotRequired[
        "capo_customer_profiles.types.intent_filter_definition.IntentFilterDefinition"
    ]
    """<p>Defines a filter on the intents of a profile. When set, the destination is triggered only if the event trigger conditions are met and the profile's intents also meet this filter. The intent types used in the filter must be enabled in the intent definition of the domain.</p>"""
    event_trigger_limits: NotRequired[
        "capo_customer_profiles.types.event_trigger_limits.EventTriggerLimits"
    ]
    """<p>Defines limits controlling whether an event triggers the destination, based on ingestion latency and the number of invocations per profile over specific time periods.</p>"""
    tags: NotRequired["capo_customer_profiles.types.tag_map.TagMap"]
    """<p>An array of key-value pairs to apply to this resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateEventTriggerRequest) -> dict:
    out: dict = {}
    out["ObjectTypeName"] = value["object_type_name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_customer_profiles.types.event_trigger_conditions

    out["EventTriggerConditions"] = (
        capo_customer_profiles.types.event_trigger_conditions._serialize_json(
            value["event_trigger_conditions"]
        )
    )
    if "segment_filter" in value:
        out["SegmentFilter"] = value["segment_filter"]
    if "intent_filter_definition" in value:
        import capo_customer_profiles.types.intent_filter_definition

        out["IntentFilterDefinition"] = (
            capo_customer_profiles.types.intent_filter_definition._serialize_json(
                value["intent_filter_definition"]
            )
        )
    if "event_trigger_limits" in value:
        import capo_customer_profiles.types.event_trigger_limits

        out["EventTriggerLimits"] = (
            capo_customer_profiles.types.event_trigger_limits._serialize_json(
                value["event_trigger_limits"]
            )
        )
    if "tags" in value:
        import capo_customer_profiles.types.tag_map

        out["Tags"] = capo_customer_profiles.types.tag_map._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateEventTriggerRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "event_trigger_conditions" in value:
        out["event_trigger_conditions"] = "*** Sensitive Data Redacted ***"
    return out
