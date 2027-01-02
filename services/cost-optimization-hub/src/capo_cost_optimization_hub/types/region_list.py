"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#RegionList``."""

from typing import TypeAlias

RegionList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RegionList) -> list:
    return list(value)
