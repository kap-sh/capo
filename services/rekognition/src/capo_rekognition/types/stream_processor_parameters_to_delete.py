"""Generated from Smithy shape ``com.amazonaws.rekognition#StreamProcessorParametersToDelete``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.stream_processor_parameter_to_delete

StreamProcessorParametersToDelete: TypeAlias = list[
    "capo_rekognition.types.stream_processor_parameter_to_delete.StreamProcessorParameterToDelete"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StreamProcessorParametersToDelete) -> list:
    import capo_rekognition.types.stream_processor_parameter_to_delete

    out: list = []
    for item in value:
        out.append(
            capo_rekognition.types.stream_processor_parameter_to_delete._serialize_aws_json_1_1(
                item
            )
        )
    return out
