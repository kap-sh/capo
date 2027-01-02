"""Generated from Smithy shape ``com.amazonaws.sagemaker#SpaceFeature``."""

from typing import Literal, TypeAlias, cast

SpaceFeature: TypeAlias = Literal[
    "RemoteAccess",
    "QuickStartTemplates",
    "SharedSpaceCreation",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SpaceFeature) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SpaceFeature:
    return cast(SpaceFeature, data)
