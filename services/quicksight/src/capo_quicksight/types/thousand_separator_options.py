"""Generated from Smithy shape ``com.amazonaws.quicksight#ThousandSeparatorOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.digit_grouping_style
    import capo_quicksight.types.numeric_separator_symbol
    import capo_quicksight.types.visibility


class ThousandSeparatorOptions(TypedDict, closed=True):
    symbol: NotRequired[
        "capo_quicksight.types.numeric_separator_symbol.NumericSeparatorSymbol"
    ]
    """<p>Determines the thousands separator symbol.</p>"""
    visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>Determines the visibility of the thousands separator.</p>"""
    grouping_style: NotRequired[
        "capo_quicksight.types.digit_grouping_style.DigitGroupingStyle"
    ]
    """<p>Determines the way numbers are styled to accommodate different readability standards. The <code>DEFAULT</code> value uses the standard international grouping system and groups numbers by the thousands. The <code>LAKHS</code> value uses the Indian numbering system and groups numbers by lakhs and crores.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ThousandSeparatorOptions) -> dict:
    out: dict = {}
    if "symbol" in value:
        import capo_quicksight.types.numeric_separator_symbol

        out["Symbol"] = capo_quicksight.types.numeric_separator_symbol._serialize_json(
            value["symbol"]
        )
    if "visibility" in value:
        import capo_quicksight.types.visibility

        out["Visibility"] = capo_quicksight.types.visibility._serialize_json(
            value["visibility"]
        )
    if "grouping_style" in value:
        import capo_quicksight.types.digit_grouping_style

        out["GroupingStyle"] = (
            capo_quicksight.types.digit_grouping_style._serialize_json(
                value["grouping_style"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ThousandSeparatorOptions:
    out: ThousandSeparatorOptions = {}  # type: ignore[typeddict-item]
    if data.get("Symbol") is not None:
        import capo_quicksight.types.numeric_separator_symbol

        out["symbol"] = (
            capo_quicksight.types.numeric_separator_symbol._deserialize_json(
                data["Symbol"]
            )
        )
    if data.get("Visibility") is not None:
        import capo_quicksight.types.visibility

        out["visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["Visibility"]
        )
    if data.get("GroupingStyle") is not None:
        import capo_quicksight.types.digit_grouping_style

        out["grouping_style"] = (
            capo_quicksight.types.digit_grouping_style._deserialize_json(
                data["GroupingStyle"]
            )
        )
    return out
