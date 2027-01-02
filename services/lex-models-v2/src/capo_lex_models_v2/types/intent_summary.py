"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#IntentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.display_name
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.input_contexts_list
    import capo_lex_models_v2.types.intent_signature
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.output_contexts_list
    import capo_lex_models_v2.types.timestamp


class IntentSummary(TypedDict, closed=True):
    intent_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier assigned to the intent. Use this ID to get detailed information about the intent with the <code>DescribeIntent</code> operation.</p>"""
    intent_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name of the intent.</p>"""
    intent_display_name: NotRequired[
        "capo_lex_models_v2.types.display_name.DisplayName"
    ]
    """<p>The display name of the intent.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description of the intent.</p>"""
    parent_intent_signature: NotRequired[
        "capo_lex_models_v2.types.intent_signature.IntentSignature"
    ]
    """<p>If this intent is derived from a built-in intent, the name of the parent intent.</p>"""
    input_contexts: NotRequired[
        "capo_lex_models_v2.types.input_contexts_list.InputContextsList"
    ]
    """<p>The input contexts that must be active for this intent to be considered for recognition.</p>"""
    output_contexts: NotRequired[
        "capo_lex_models_v2.types.output_contexts_list.OutputContextsList"
    ]
    """<p>The output contexts that are activated when this intent is fulfilled.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The timestamp of the date and time that the intent was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IntentSummary:
    out: IntentSummary = {}  # type: ignore[typeddict-item]
    if data.get("intentId") is not None:
        out["intent_id"] = data["intentId"]
    if data.get("intentName") is not None:
        out["intent_name"] = data["intentName"]
    if data.get("intentDisplayName") is not None:
        out["intent_display_name"] = data["intentDisplayName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("parentIntentSignature") is not None:
        out["parent_intent_signature"] = data["parentIntentSignature"]
    if data.get("inputContexts") is not None:
        import capo_lex_models_v2.types.input_contexts_list

        out["input_contexts"] = (
            capo_lex_models_v2.types.input_contexts_list._deserialize_json(
                data["inputContexts"]
            )
        )
    if data.get("outputContexts") is not None:
        import capo_lex_models_v2.types.output_contexts_list

        out["output_contexts"] = (
            capo_lex_models_v2.types.output_contexts_list._deserialize_json(
                data["outputContexts"]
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
