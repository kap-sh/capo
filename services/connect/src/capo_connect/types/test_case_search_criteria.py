"""Generated from Smithy shape ``com.amazonaws.connect#TestCaseSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.string_condition
    import capo_connect.types.test_case_search_condition_list
    import capo_connect.types.test_case_status


class TestCaseSearchCriteria(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.test_case_search_condition_list.TestCaseSearchConditionList"
    ]
    """<p>A list of conditions which would be applied together with an OR condition.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.test_case_search_condition_list.TestCaseSearchConditionList"
    ]
    """<p>A list of conditions which would be applied together with an AND condition.</p>"""
    string_condition: NotRequired["capo_connect.types.string_condition.StringCondition"]
    """<p>A leaf node condition which can be used to specify a string condition.</p>"""
    status_condition: NotRequired["capo_connect.types.test_case_status.TestCaseStatus"]
    """<p>The status of the test case.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TestCaseSearchCriteria) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.test_case_search_condition_list

        out["OrConditions"] = (
            capo_connect.types.test_case_search_condition_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_conditions" in value:
        import capo_connect.types.test_case_search_condition_list

        out["AndConditions"] = (
            capo_connect.types.test_case_search_condition_list._serialize_json(
                value["and_conditions"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.string_condition

        out["StringCondition"] = capo_connect.types.string_condition._serialize_json(
            value["string_condition"]
        )
    if "status_condition" in value:
        import capo_connect.types.test_case_status

        out["StatusCondition"] = capo_connect.types.test_case_status._serialize_json(
            value["status_condition"]
        )
    return out
