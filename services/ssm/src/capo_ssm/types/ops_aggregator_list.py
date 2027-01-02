"""Generated from Smithy shape ``com.amazonaws.ssm#OpsAggregatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.ops_aggregator

OpsAggregatorList: TypeAlias = list["capo_ssm.types.ops_aggregator.OpsAggregator"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsAggregatorList) -> list:
    import capo_ssm.types.ops_aggregator

    out: list = []
    for item in value:
        out.append(capo_ssm.types.ops_aggregator._serialize_aws_json_1_1(item))
    return out
