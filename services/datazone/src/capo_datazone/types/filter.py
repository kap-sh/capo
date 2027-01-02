"""Generated from Smithy shape ``com.amazonaws.datazone#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.attribute
    import capo_datazone.types.filter_operator


class Filter(TypedDict, closed=True):
    attribute: "capo_datazone.types.attribute.Attribute"
    """<p>A search filter attribute in Amazon DataZone.</p>"""
    value: "str"
    """<p>A search filter string value in Amazon DataZone.</p>"""
    int_value: NotRequired["int"]
    """<p>A search filter integer value in Amazon DataZone.</p>"""
    operator: "capo_datazone.types.filter_operator.FilterOperator"
    """<p>Specifies the search filter operator.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Filter) -> dict:
    out: dict = {}
    out["attribute"] = value["attribute"]
    out["value"] = value.get("value", "")
    if "int_value" in value:
        out["intValue"] = value["int_value"]
    import capo_datazone.types.filter_operator

    out["operator"] = capo_datazone.types.filter_operator._serialize_json(
        value.get("operator", "EQ")
    )
    return out
