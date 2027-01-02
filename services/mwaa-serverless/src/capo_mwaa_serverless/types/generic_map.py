"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#GenericMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.generic_string

GenericMap: TypeAlias = dict[
    "capo_mwaa_serverless.types.generic_string.GenericString",
    "capo_mwaa_serverless.types.generic_string.GenericString",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GenericMap:
    out: GenericMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
