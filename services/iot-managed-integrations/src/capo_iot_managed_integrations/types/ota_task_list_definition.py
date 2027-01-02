"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#OtaTaskListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.ota_task_summary

OtaTaskListDefinition: TypeAlias = list[
    "capo_iot_managed_integrations.types.ota_task_summary.OtaTaskSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OtaTaskListDefinition:
    import capo_iot_managed_integrations.types.ota_task_summary

    out: OtaTaskListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.ota_task_summary._deserialize_json(item)
        )
    return out
