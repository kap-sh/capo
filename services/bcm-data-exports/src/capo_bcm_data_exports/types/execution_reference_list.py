"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#ExecutionReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.execution_reference

ExecutionReferenceList: TypeAlias = list[
    "capo_bcm_data_exports.types.execution_reference.ExecutionReference"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExecutionReferenceList:
    import capo_bcm_data_exports.types.execution_reference

    out: ExecutionReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_data_exports.types.execution_reference._deserialize_aws_json_1_1(
                item
            )
        )
    return out
