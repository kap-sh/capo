"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.built_in_or_custom_slot_type_id
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.prompt_specification
    import capo_lex_models_v2.types.slot_constraint
    import capo_lex_models_v2.types.timestamp


class SlotSummary(TypedDict, closed=True):
    slot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the slot.</p>"""
    slot_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name given to the slot.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description of the slot.</p>"""
    slot_constraint: NotRequired[
        "capo_lex_models_v2.types.slot_constraint.SlotConstraint"
    ]
    """<p>Whether the slot is required or optional. An intent is complete when all required slots are filled.</p>"""
    slot_type_id: NotRequired[
        "capo_lex_models_v2.types.built_in_or_custom_slot_type_id.BuiltInOrCustomSlotTypeId"
    ]
    """<p>The unique identifier for the slot type that defines the values for the slot.</p>"""
    value_elicitation_prompt_specification: NotRequired[
        "capo_lex_models_v2.types.prompt_specification.PromptSpecification"
    ]
    """<p>Prompts that are sent to the user to elicit a value for the slot.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The timestamp of the last date and time that the slot was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SlotSummary:
    out: SlotSummary = {}  # type: ignore[typeddict-item]
    if data.get("slotId") is not None:
        out["slot_id"] = data["slotId"]
    if data.get("slotName") is not None:
        out["slot_name"] = data["slotName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("slotConstraint") is not None:
        import capo_lex_models_v2.types.slot_constraint

        out["slot_constraint"] = (
            capo_lex_models_v2.types.slot_constraint._deserialize_json(
                data["slotConstraint"]
            )
        )
    if data.get("slotTypeId") is not None:
        out["slot_type_id"] = data["slotTypeId"]
    if data.get("valueElicitationPromptSpecification") is not None:
        import capo_lex_models_v2.types.prompt_specification

        out["value_elicitation_prompt_specification"] = (
            capo_lex_models_v2.types.prompt_specification._deserialize_json(
                data["valueElicitationPromptSpecification"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    return out
