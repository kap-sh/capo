"""Generated from Smithy shape ``com.amazonaws.cleanrooms#QueryConstraintRequireOverlap``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_rule_column_list


class QueryConstraintRequireOverlap(TypedDict, closed=True):
    columns: NotRequired[
        "capo_cleanrooms.types.analysis_rule_column_list.AnalysisRuleColumnList"
    ]
    """<p>The columns that are required to overlap.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QueryConstraintRequireOverlap:
    out: QueryConstraintRequireOverlap = {}  # type: ignore[typeddict-item]
    if data.get("columns") is not None:
        import capo_cleanrooms.types.analysis_rule_column_list

        out["columns"] = (
            capo_cleanrooms.types.analysis_rule_column_list._deserialize_json(
                data["columns"]
            )
        )
    return out
