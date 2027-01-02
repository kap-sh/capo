"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SolutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.solution_base

SolutionList: TypeAlias = list[
    "capo_partnercentral_selling.types.solution_base.SolutionBase"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SolutionList:
    import capo_partnercentral_selling.types.solution_base

    out: SolutionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.solution_base._deserialize_aws_json_1_0(
                item
            )
        )
    return out
