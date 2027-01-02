"""Generated from Smithy shape ``com.amazonaws.dynamodb#GlobalTableWitnessGroupUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.global_table_witness_group_update

GlobalTableWitnessGroupUpdateList: TypeAlias = list[
    "capo_dynamodb.types.global_table_witness_group_update.GlobalTableWitnessGroupUpdate"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GlobalTableWitnessGroupUpdateList) -> list:
    import capo_dynamodb.types.global_table_witness_group_update

    out: list = []
    for item in value:
        out.append(
            capo_dynamodb.types.global_table_witness_group_update._serialize_aws_json_1_0(
                item
            )
        )
    return out
