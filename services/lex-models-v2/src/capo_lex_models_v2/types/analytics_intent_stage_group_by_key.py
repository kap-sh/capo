"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsIntentStageGroupByKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_group_by_value
    import capo_lex_models_v2.types.analytics_intent_stage_field


class AnalyticsIntentStageGroupByKey(TypedDict, closed=True):
    name: NotRequired[
        "capo_lex_models_v2.types.analytics_intent_stage_field.AnalyticsIntentStageField"
    ]
    """<p>A category by which the intent stage analytics were grouped.</p>"""
    value: NotRequired[
        "capo_lex_models_v2.types.analytics_group_by_value.AnalyticsGroupByValue"
    ]
    """<p>A member of the category by which the intent stage analytics were grouped.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyticsIntentStageGroupByKey:
    out: AnalyticsIntentStageGroupByKey = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_lex_models_v2.types.analytics_intent_stage_field

        out["name"] = (
            capo_lex_models_v2.types.analytics_intent_stage_field._deserialize_json(
                data["name"]
            )
        )
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
