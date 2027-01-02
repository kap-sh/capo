"""Generated from Smithy shape ``com.amazonaws.connect#EmailAddressSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.email_address_search_condition_list
    import capo_connect.types.string_condition


class EmailAddressSearchCriteria(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.email_address_search_condition_list.EmailAddressSearchConditionList"
    ]
    """<p>A list of conditions which would be applied together with an OR condition.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.email_address_search_condition_list.EmailAddressSearchConditionList"
    ]
    """<p>A list of conditions which would be applied together with an AND condition.</p>"""
    string_condition: NotRequired["capo_connect.types.string_condition.StringCondition"]


# --- restJson1 ser/de ---
def _serialize_json(value: EmailAddressSearchCriteria) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.email_address_search_condition_list

        out["OrConditions"] = (
            capo_connect.types.email_address_search_condition_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_conditions" in value:
        import capo_connect.types.email_address_search_condition_list

        out["AndConditions"] = (
            capo_connect.types.email_address_search_condition_list._serialize_json(
                value["and_conditions"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.string_condition

        out["StringCondition"] = capo_connect.types.string_condition._serialize_json(
            value["string_condition"]
        )
    return out
