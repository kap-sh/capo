"""Generated from Smithy shape ``com.amazonaws.lightsail#InstanceHealthStatusDetailName``."""

from typing import Literal, TypeAlias, cast

InstanceHealthStatusDetailName: TypeAlias = Literal["reachability",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> InstanceHealthStatusDetailName:
    return cast(InstanceHealthStatusDetailName, data)
