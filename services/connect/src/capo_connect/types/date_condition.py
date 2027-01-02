"""Generated from Smithy shape ``com.amazonaws.connect#DateCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.date_comparison_type
    import capo_connect.types.date_year_month_day_format
    import capo_connect.types.string


class DateCondition(TypedDict, closed=True):
    field_name: NotRequired["capo_connect.types.string.String"]
    """<p>An object to specify the hours of operation override date field.</p>"""
    value: NotRequired[
        "capo_connect.types.date_year_month_day_format.DateYearMonthDayFormat"
    ]
    """<p>An object to specify the hours of operation override date value.</p>"""
    comparison_type: NotRequired[
        "capo_connect.types.date_comparison_type.DateComparisonType"
    ]
    """<p>An object to specify the hours of operation override date condition <code>comparisonType</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DateCondition) -> dict:
    out: dict = {}
    if "field_name" in value:
        out["FieldName"] = value["field_name"]
    if "value" in value:
        out["Value"] = value["value"]
    if "comparison_type" in value:
        import capo_connect.types.date_comparison_type

        out["ComparisonType"] = capo_connect.types.date_comparison_type._serialize_json(
            value["comparison_type"]
        )
    return out
