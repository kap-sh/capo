"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListOfExternalModelOutputs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.external_model_outputs

ListOfExternalModelOutputs: TypeAlias = list[
    "capo_frauddetector.types.external_model_outputs.ExternalModelOutputs"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfExternalModelOutputs:
    import capo_frauddetector.types.external_model_outputs

    out: ListOfExternalModelOutputs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.external_model_outputs._deserialize_aws_json_1_1(
                item
            )
        )
    return out
