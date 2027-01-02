"""Generated from Smithy shape ``com.amazonaws.evs#EsxVersionList``."""

from typing import TypeAlias

EsxVersionList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EsxVersionList:
    return [item for item in data if item is not None]
