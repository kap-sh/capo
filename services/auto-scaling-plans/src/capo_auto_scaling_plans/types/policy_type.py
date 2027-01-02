"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#PolicyType``."""

from typing import Literal, TypeAlias, cast

PolicyType: TypeAlias = Literal["TargetTrackingScaling",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> PolicyType:
    return cast(PolicyType, data)
