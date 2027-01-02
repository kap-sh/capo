"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsBinKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_bin_by_name
    import capo_lex_models_v2.types.analytics_bin_value


class AnalyticsBinKey(TypedDict, closed=True):
    name: NotRequired[
        "capo_lex_models_v2.types.analytics_bin_by_name.AnalyticsBinByName"
    ]
    """<p>The criterion by which to bin the results.</p>"""
    value: NotRequired["capo_lex_models_v2.types.analytics_bin_value.AnalyticsBinValue"]
    """<p>The value of the criterion that defines the bin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyticsBinKey:
    out: AnalyticsBinKey = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_lex_models_v2.types.analytics_bin_by_name

        out["name"] = capo_lex_models_v2.types.analytics_bin_by_name._deserialize_json(
            data["name"]
        )
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
