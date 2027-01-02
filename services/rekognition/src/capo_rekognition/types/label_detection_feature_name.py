"""Generated from Smithy shape ``com.amazonaws.rekognition#LabelDetectionFeatureName``."""

from typing import Literal, TypeAlias

LabelDetectionFeatureName: TypeAlias = Literal["GENERAL_LABELS",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LabelDetectionFeatureName) -> str:
    return value
