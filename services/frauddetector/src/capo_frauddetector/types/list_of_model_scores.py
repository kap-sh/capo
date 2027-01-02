"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListOfModelScores``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.model_scores

ListOfModelScores: TypeAlias = list["capo_frauddetector.types.model_scores.ModelScores"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfModelScores:
    import capo_frauddetector.types.model_scores

    out: ListOfModelScores = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.model_scores._deserialize_aws_json_1_1(item)
        )
    return out
