"""Generated from Smithy shape ``com.amazonaws.lakeformation#LFTagExpressionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.lf_tag_expression

LFTagExpressionsList: TypeAlias = list[
    "capo_lakeformation.types.lf_tag_expression.LFTagExpression"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LFTagExpressionsList:
    import capo_lakeformation.types.lf_tag_expression

    out: LFTagExpressionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.lf_tag_expression._deserialize_json(item))
    return out
