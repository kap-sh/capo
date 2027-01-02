"""Generated from Smithy shape ``com.amazonaws.connect#DataTableSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.data_table_search_condition_list
    import capo_connect.types.string_condition


class DataTableSearchCriteria(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.data_table_search_condition_list.DataTableSearchConditionList"
    ]
    """<p>The criteria's or conditions.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.data_table_search_condition_list.DataTableSearchConditionList"
    ]
    """<p>The criteria's and conditions.</p>"""
    string_condition: NotRequired["capo_connect.types.string_condition.StringCondition"]


# --- restJson1 ser/de ---
def _serialize_json(value: DataTableSearchCriteria) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.data_table_search_condition_list

        out["OrConditions"] = (
            capo_connect.types.data_table_search_condition_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_conditions" in value:
        import capo_connect.types.data_table_search_condition_list

        out["AndConditions"] = (
            capo_connect.types.data_table_search_condition_list._serialize_json(
                value["and_conditions"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.string_condition

        out["StringCondition"] = capo_connect.types.string_condition._serialize_json(
            value["string_condition"]
        )
    return out
