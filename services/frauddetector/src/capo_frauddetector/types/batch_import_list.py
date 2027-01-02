"""Generated from Smithy shape ``com.amazonaws.frauddetector#BatchImportList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.batch_import

BatchImportList: TypeAlias = list["capo_frauddetector.types.batch_import.BatchImport"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchImportList:
    import capo_frauddetector.types.batch_import

    out: BatchImportList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.batch_import._deserialize_aws_json_1_1(item)
        )
    return out
