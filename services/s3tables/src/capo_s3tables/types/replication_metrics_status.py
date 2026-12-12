"""Generated from Smithy shape ``com.amazonaws.s3tables#ReplicationMetricsStatus``."""

from typing import Literal, TypeAlias, cast

ReplicationMetricsStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- restJson1 ser/de ---
def serialize_json(value: ReplicationMetricsStatus) -> str:
    return value


def deserialize_json(data: str) -> ReplicationMetricsStatus:
    return cast(ReplicationMetricsStatus, data)
