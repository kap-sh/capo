"""Generated from Smithy shape ``com.amazonaws.rekognition#Attribute``."""

from typing import Literal, TypeAlias

Attribute: TypeAlias = Literal[
    "DEFAULT",
    "ALL",
    "AGE_RANGE",
    "BEARD",
    "EMOTIONS",
    "EYE_DIRECTION",
    "EYEGLASSES",
    "EYES_OPEN",
    "GENDER",
    "MOUTH_OPEN",
    "MUSTACHE",
    "FACE_OCCLUDED",
    "SMILE",
    "SUNGLASSES",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Attribute) -> str:
    return value
