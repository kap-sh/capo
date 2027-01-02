"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotTypeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.filter_values
    import capo_lex_models_v2.types.slot_type_filter_name
    import capo_lex_models_v2.types.slot_type_filter_operator


class SlotTypeFilter(TypedDict, closed=True):
    name: "capo_lex_models_v2.types.slot_type_filter_name.SlotTypeFilterName"
    """<p>The name of the field to use for filtering.</p>"""
    values: "capo_lex_models_v2.types.filter_values.FilterValues"
    """<p>The value to use to filter the response.</p>"""
    operator: (
        "capo_lex_models_v2.types.slot_type_filter_operator.SlotTypeFilterOperator"
    )
    """<p>The operator to use for the filter. Specify <code>EQ</code> when the <code>ListSlotTypes</code> operation should return only aliases that equal the specified value. Specify <code>CO</code> when the <code>ListSlotTypes</code> operation should return aliases that contain the specified value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SlotTypeFilter) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.slot_type_filter_name

    out["name"] = capo_lex_models_v2.types.slot_type_filter_name._serialize_json(
        value["name"]
    )
    import capo_lex_models_v2.types.filter_values

    out["values"] = capo_lex_models_v2.types.filter_values._serialize_json(
        value["values"]
    )
    import capo_lex_models_v2.types.slot_type_filter_operator

    out["operator"] = (
        capo_lex_models_v2.types.slot_type_filter_operator._serialize_json(
            value["operator"]
        )
    )
    return out
