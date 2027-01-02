"""Generated from Smithy shape ``com.amazonaws.glue#ComputeEnvironments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.compute_environment

ComputeEnvironments: TypeAlias = list[
    "capo_glue.types.compute_environment.ComputeEnvironment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ComputeEnvironments:
    import capo_glue.types.compute_environment

    out: ComputeEnvironments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.compute_environment._deserialize_aws_json_1_1(item))
    return out
