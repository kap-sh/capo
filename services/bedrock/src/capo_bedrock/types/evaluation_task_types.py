"""Generated from Smithy shape ``com.amazonaws.bedrock#EvaluationTaskTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.evaluation_task_type

EvaluationTaskTypes: TypeAlias = list[
    "capo_bedrock.types.evaluation_task_type.EvaluationTaskType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationTaskTypes:
    import capo_bedrock.types.evaluation_task_type

    out: EvaluationTaskTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.evaluation_task_type._deserialize_json(item))
    return out
