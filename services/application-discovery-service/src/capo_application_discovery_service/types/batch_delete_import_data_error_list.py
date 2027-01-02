"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#BatchDeleteImportDataErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.batch_delete_import_data_error

BatchDeleteImportDataErrorList: TypeAlias = list[
    "capo_application_discovery_service.types.batch_delete_import_data_error.BatchDeleteImportDataError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchDeleteImportDataErrorList:
    import capo_application_discovery_service.types.batch_delete_import_data_error

    out: BatchDeleteImportDataErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.batch_delete_import_data_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
