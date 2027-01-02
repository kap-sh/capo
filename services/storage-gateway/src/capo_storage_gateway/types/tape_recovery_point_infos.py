"""Generated from Smithy shape ``com.amazonaws.storagegateway#TapeRecoveryPointInfos``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.tape_recovery_point_info

TapeRecoveryPointInfos: TypeAlias = list[
    "capo_storage_gateway.types.tape_recovery_point_info.TapeRecoveryPointInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TapeRecoveryPointInfos:
    import capo_storage_gateway.types.tape_recovery_point_info

    out: TapeRecoveryPointInfos = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.tape_recovery_point_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out
