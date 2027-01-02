"""Generated from Smithy shape ``com.amazonaws.ecs#Failures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.failure

Failures: TypeAlias = list["capo_ecs.types.failure.Failure"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Failures:
    import capo_ecs.types.failure

    out: Failures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.failure._deserialize_aws_json_1_1(item))
    return out
