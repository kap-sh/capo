"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CodegenJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.codegen_job_summary

CodegenJobSummaryList: TypeAlias = list[
    "capo_amplifyuibuilder.types.codegen_job_summary.CodegenJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodegenJobSummaryList:
    import capo_amplifyuibuilder.types.codegen_job_summary

    out: CodegenJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifyuibuilder.types.codegen_job_summary._deserialize_json(item)
        )
    return out
