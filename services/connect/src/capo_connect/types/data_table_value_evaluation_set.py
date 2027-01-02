"""Generated from Smithy shape ``com.amazonaws.connect#DataTableValueEvaluationSet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.attribute_name_list
    import capo_connect.types.primary_values_set


class DataTableValueEvaluationSet(TypedDict, closed=True):
    primary_values: NotRequired[
        "capo_connect.types.primary_values_set.PrimaryValuesSet"
    ]
    """<p>The set's primary values.</p>"""
    attribute_names: "capo_connect.types.attribute_name_list.AttributeNameList"
    """<p>The set's attribute names.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataTableValueEvaluationSet) -> dict:
    out: dict = {}
    if "primary_values" in value:
        import capo_connect.types.primary_values_set

        out["PrimaryValues"] = capo_connect.types.primary_values_set._serialize_json(
            value["primary_values"]
        )
    import capo_connect.types.attribute_name_list

    out["AttributeNames"] = capo_connect.types.attribute_name_list._serialize_json(
        value["attribute_names"]
    )
    return out
