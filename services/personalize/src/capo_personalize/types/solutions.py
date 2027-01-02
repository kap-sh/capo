"""Generated from Smithy shape ``com.amazonaws.personalize#Solutions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.solution_summary

Solutions: TypeAlias = list["capo_personalize.types.solution_summary.SolutionSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Solutions:
    import capo_personalize.types.solution_summary

    out: Solutions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.solution_summary._deserialize_aws_json_1_1(item)
        )
    return out
