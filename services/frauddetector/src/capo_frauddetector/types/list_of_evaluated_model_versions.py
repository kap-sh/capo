"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListOfEvaluatedModelVersions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.evaluated_model_version

ListOfEvaluatedModelVersions: TypeAlias = list[
    "capo_frauddetector.types.evaluated_model_version.EvaluatedModelVersion"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfEvaluatedModelVersions:
    import capo_frauddetector.types.evaluated_model_version

    out: ListOfEvaluatedModelVersions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.evaluated_model_version._deserialize_aws_json_1_1(
                item
            )
        )
    return out
