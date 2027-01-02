"""Generated from Smithy shape ``com.amazonaws.quicksight#KnowledgeBaseSearchFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.knowledge_base_search_filter_name
    import capo_quicksight.types.knowledge_base_search_operator


class KnowledgeBaseSearchFilter(TypedDict, closed=True):
    name: "capo_quicksight.types.knowledge_base_search_filter_name.KnowledgeBaseSearchFilterName"
    """<p>The name of the field to filter on.</p>"""
    operator: "capo_quicksight.types.knowledge_base_search_operator.KnowledgeBaseSearchOperator"
    """<p>The comparison operator to use for the filter.</p>"""
    value: "str"
    """<p>The value to filter on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KnowledgeBaseSearchFilter) -> dict:
    out: dict = {}
    import capo_quicksight.types.knowledge_base_search_filter_name

    out["name"] = (
        capo_quicksight.types.knowledge_base_search_filter_name._serialize_json(
            value["name"]
        )
    )
    import capo_quicksight.types.knowledge_base_search_operator

    out["operator"] = (
        capo_quicksight.types.knowledge_base_search_operator._serialize_json(
            value["operator"]
        )
    )
    out["value"] = value["value"]
    return out
