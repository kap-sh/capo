"""Generated from Smithy shape ``com.amazonaws.personalize#SolutionVersions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.solution_version_summary

SolutionVersions: TypeAlias = list[
    "capo_personalize.types.solution_version_summary.SolutionVersionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SolutionVersions:
    import capo_personalize.types.solution_version_summary

    out: SolutionVersions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.solution_version_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
