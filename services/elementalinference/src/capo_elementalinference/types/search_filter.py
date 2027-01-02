"""Generated from Smithy shape ``com.amazonaws.elementalinference#SearchFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elementalinference.types.filter_name
    import capo_elementalinference.types.filter_value_list


class SearchFilter(TypedDict, closed=True):
    name: "capo_elementalinference.types.filter_name.FilterName"
    """<p>The dimension of the fixture to filter on. Valid values: COMPETITOR.</p>"""
    values: "capo_elementalinference.types.filter_value_list.FilterValueList"
    """<p>An array of values to match in the dimension that you specified in name. You can specify up to 10 values. A fixture appears in the results if it matches at least one of these values. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchFilter) -> dict:
    out: dict = {}
    import capo_elementalinference.types.filter_name

    out["name"] = capo_elementalinference.types.filter_name._serialize_json(
        value["name"]
    )
    import capo_elementalinference.types.filter_value_list

    out["values"] = capo_elementalinference.types.filter_value_list._serialize_json(
        value["values"]
    )
    return out
