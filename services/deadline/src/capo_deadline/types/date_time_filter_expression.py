"""Generated from Smithy shape ``com.amazonaws.deadline#DateTimeFilterExpression``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.comparison_operator
    import capo_deadline.types.string
    import capo_deadline.types.timestamp


class DateTimeFilterExpression(TypedDict, closed=True):
    name: "capo_deadline.types.string.String"
    """The name of the date-time field to filter on."""
    operator: "capo_deadline.types.comparison_operator.ComparisonOperator"
    """The type of comparison to use to filter the results. `NOT_EQUAL`, `ANY_EQUALS`, and `ALL_NOT_EQUALS` aren't supported."""
    date_time: "capo_deadline.types.timestamp.Timestamp"
    """The date and time."""


# --- restJson1 ser/de ---
def _serialize_json(value: DateTimeFilterExpression) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_deadline.types.comparison_operator

    out["operator"] = capo_deadline.types.comparison_operator._serialize_json(
        value["operator"]
    )
    import capo_deadline._protocol.serialize

    out["dateTime"] = capo_deadline._protocol.serialize.fmt_date_time(
        value["date_time"]
    )
    return out
