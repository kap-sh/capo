"""Generated from Smithy shape ``com.amazonaws.frauddetector#ExternalModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.external_model

ExternalModelList: TypeAlias = list[
    "capo_frauddetector.types.external_model.ExternalModel"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExternalModelList:
    import capo_frauddetector.types.external_model

    out: ExternalModelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.external_model._deserialize_aws_json_1_1(item)
        )
    return out
