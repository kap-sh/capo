"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsUtteranceAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_utterance_attribute_name


class AnalyticsUtteranceAttribute(TypedDict, closed=True):
    name: "capo_lex_models_v2.types.analytics_utterance_attribute_name.AnalyticsUtteranceAttributeName"
    """<p>An attribute to return. The only available attribute is the intent that the bot mapped the utterance to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsUtteranceAttribute) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.analytics_utterance_attribute_name

    out["name"] = (
        capo_lex_models_v2.types.analytics_utterance_attribute_name._serialize_json(
            value["name"]
        )
    )
    return out
