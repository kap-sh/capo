"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#OtaTaskExecutionSummaries``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.managed_thing_id
    import capo_iot_managed_integrations.types.ota_task_execution_summary


class OtaTaskExecutionSummaries(TypedDict, closed=True):
    task_execution_summary: NotRequired[
        "capo_iot_managed_integrations.types.ota_task_execution_summary.OtaTaskExecutionSummary"
    ]
    """<p>Structure representing one over-the-air (OTA) task execution summary</p>"""
    managed_thing_id: NotRequired[
        "capo_iot_managed_integrations.types.managed_thing_id.ManagedThingId"
    ]
    """<p>The id of a managed thing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OtaTaskExecutionSummaries:
    out: OtaTaskExecutionSummaries = {}  # type: ignore[typeddict-item]
    if data.get("TaskExecutionSummary") is not None:
        import capo_iot_managed_integrations.types.ota_task_execution_summary

        out["task_execution_summary"] = (
            capo_iot_managed_integrations.types.ota_task_execution_summary._deserialize_json(
                data["TaskExecutionSummary"]
            )
        )
    if data.get("ManagedThingId") is not None:
        out["managed_thing_id"] = data["ManagedThingId"]
    return out
