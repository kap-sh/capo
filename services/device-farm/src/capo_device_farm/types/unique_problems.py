"""Generated from Smithy shape ``com.amazonaws.devicefarm#UniqueProblems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.unique_problem

UniqueProblems: TypeAlias = list["capo_device_farm.types.unique_problem.UniqueProblem"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UniqueProblems:
    import capo_device_farm.types.unique_problem

    out: UniqueProblems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.unique_problem._deserialize_aws_json_1_1(item)
        )
    return out
