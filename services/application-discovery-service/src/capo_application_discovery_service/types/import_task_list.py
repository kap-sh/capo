"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#ImportTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.import_task

ImportTaskList: TypeAlias = list[
    "capo_application_discovery_service.types.import_task.ImportTask"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImportTaskList:
    import capo_application_discovery_service.types.import_task

    out: ImportTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.import_task._deserialize_aws_json_1_1(
                item
            )
        )
    return out
