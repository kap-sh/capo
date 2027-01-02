"""Generated from Smithy shape ``com.amazonaws.rekognition#StreamProcessorParameterToDelete``."""

from typing import Literal, TypeAlias

StreamProcessorParameterToDelete: TypeAlias = Literal[
    "ConnectedHomeMinConfidence",
    "RegionsOfInterest",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StreamProcessorParameterToDelete) -> str:
    return value
