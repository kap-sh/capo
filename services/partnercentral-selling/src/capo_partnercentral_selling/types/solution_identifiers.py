"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SolutionIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.solution_identifier

SolutionIdentifiers: TypeAlias = list[
    "capo_partnercentral_selling.types.solution_identifier.SolutionIdentifier"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SolutionIdentifiers) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> SolutionIdentifiers:
    return [item for item in data if item is not None]
