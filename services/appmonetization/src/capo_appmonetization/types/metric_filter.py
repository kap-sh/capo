"""Generated from Smithy shape ``com.amazonaws.appmonetization#MetricFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.filter_operator
    import capo_appmonetization.types.filter_value_list
    import capo_appmonetization.types.identifier_field


class MetricFilter(TypedDict, closed=True):
    field: "capo_appmonetization.types.identifier_field.IdentifierField"
    """The event property key the filter is evaluated against."""
    operator: "capo_appmonetization.types.filter_operator.FilterOperator"
    """The comparison operator (EQUALS, NOT_EQUALS, IN, or NOT_IN)."""
    values: "capo_appmonetization.types.filter_value_list.FilterValueList"
    """The values the field is compared against."""


# --- restJson1 ser/de ---
def _serialize_json(value: MetricFilter) -> dict:
    out: dict = {}
    out["field"] = value["field"]
    import capo_appmonetization.types.filter_operator

    out["operator"] = capo_appmonetization.types.filter_operator._serialize_json(
        value["operator"]
    )
    import capo_appmonetization.types.filter_value_list

    out["values"] = capo_appmonetization.types.filter_value_list._serialize_json(
        value["values"]
    )
    return out


def _deserialize_json(data: dict) -> MetricFilter:
    out: MetricFilter = {}  # type: ignore[typeddict-item]
    if data.get("field") is not None:
        out["field"] = data["field"]
    else:
        out["field"] = ""
    if data.get("operator") is not None:
        import capo_appmonetization.types.filter_operator

        out["operator"] = capo_appmonetization.types.filter_operator._deserialize_json(
            data["operator"]
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_appmonetization.types.filter_operator.FilterOperator", ""
        )
    if data.get("values") is not None:
        import capo_appmonetization.types.filter_value_list

        out["values"] = capo_appmonetization.types.filter_value_list._deserialize_json(
            data["values"]
        )
    else:
        out["values"] = []
    return out
