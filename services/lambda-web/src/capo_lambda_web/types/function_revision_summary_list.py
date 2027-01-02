"""Generated from Smithy shape ``com.amazonaws.lambdaweb#FunctionRevisionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda_web.types.function_revision_summary

FunctionRevisionSummaryList: TypeAlias = list[
    "capo_lambda_web.types.function_revision_summary.FunctionRevisionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FunctionRevisionSummaryList:
    import capo_lambda_web.types.function_revision_summary

    out: FunctionRevisionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lambda_web.types.function_revision_summary._deserialize_json(item)
        )
    return out
