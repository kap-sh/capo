"""Generated from Smithy shape ``com.amazonaws.glue#SearchFilterClauseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.search_filter_clause

SearchFilterClauseList: TypeAlias = list[
    "capo_glue.types.search_filter_clause.SearchFilterClause"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SearchFilterClauseList) -> list:
    import capo_glue.types.search_filter_clause

    out: list = []
    for item in value:
        out.append(capo_glue.types.search_filter_clause._serialize_aws_json_1_1(item))
    return out
