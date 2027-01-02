"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsSessionGroupBySpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_session_field


class AnalyticsSessionGroupBySpecification(TypedDict, closed=True):
    name: "capo_lex_models_v2.types.analytics_session_field.AnalyticsSessionField"
    """<p>Specifies whether to group the session by their end state or their locale.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsSessionGroupBySpecification) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.analytics_session_field

    out["name"] = capo_lex_models_v2.types.analytics_session_field._serialize_json(
        value["name"]
    )
    return out
