"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestExecutionSortBy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.sort_order
    import capo_lex_models_v2.types.test_execution_sort_attribute


class TestExecutionSortBy(TypedDict, closed=True):
    attribute: "capo_lex_models_v2.types.test_execution_sort_attribute.TestExecutionSortAttribute"
    """<p>Specifies whether to sort the test set executions by the date and time at which the test sets were created.</p>"""
    order: "capo_lex_models_v2.types.sort_order.SortOrder"
    """<p>Specifies whether to sort in ascending or descending order.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TestExecutionSortBy) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.test_execution_sort_attribute

    out["attribute"] = (
        capo_lex_models_v2.types.test_execution_sort_attribute._serialize_json(
            value["attribute"]
        )
    )
    import capo_lex_models_v2.types.sort_order

    out["order"] = capo_lex_models_v2.types.sort_order._serialize_json(value["order"])
    return out
