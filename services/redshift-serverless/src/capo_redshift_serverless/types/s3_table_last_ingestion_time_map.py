"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#S3TableLastIngestionTimeMap``."""

from typing import TypeAlias

S3TableLastIngestionTimeMap: TypeAlias = dict["str", "str"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> S3TableLastIngestionTimeMap:
    out: S3TableLastIngestionTimeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
