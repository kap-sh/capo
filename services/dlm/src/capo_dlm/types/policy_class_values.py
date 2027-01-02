"""Generated from Smithy shape ``com.amazonaws.dlm#PolicyClassValues``."""

from typing import Literal, TypeAlias, cast

PolicyClassValues: TypeAlias = Literal["MULTI_AVAILABILITY_ZONE_POLICY",]


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyClassValues) -> str:
    return value


def _deserialize_json(data: str) -> PolicyClassValues:
    return cast(PolicyClassValues, data)
