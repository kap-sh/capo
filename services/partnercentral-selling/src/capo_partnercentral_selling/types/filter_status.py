"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#FilterStatus``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.solution_status

FilterStatus: TypeAlias = list[
    "capo_partnercentral_selling.types.solution_status.SolutionStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterStatus) -> list:
    import capo_partnercentral_selling.types.solution_status

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.solution_status._serialize_aws_json_1_0(
                item
            )
        )
    return out
