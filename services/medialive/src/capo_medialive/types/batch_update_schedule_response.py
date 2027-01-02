"""Generated from Smithy shape ``com.amazonaws.medialive#BatchUpdateScheduleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.batch_schedule_action_create_result
    import capo_medialive.types.batch_schedule_action_delete_result


class BatchUpdateScheduleResponse(TypedDict, closed=True):
    creates: NotRequired[
        "capo_medialive.types.batch_schedule_action_create_result.BatchScheduleActionCreateResult"
    ]
    """Schedule actions created in the schedule."""
    deletes: NotRequired[
        "capo_medialive.types.batch_schedule_action_delete_result.BatchScheduleActionDeleteResult"
    ]
    """Schedule actions deleted from the schedule."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchUpdateScheduleResponse:
    out: BatchUpdateScheduleResponse = {}  # type: ignore[typeddict-item]
    if data.get("creates") is not None:
        import capo_medialive.types.batch_schedule_action_create_result

        out["creates"] = (
            capo_medialive.types.batch_schedule_action_create_result._deserialize_json(
                data["creates"]
            )
        )
    if data.get("deletes") is not None:
        import capo_medialive.types.batch_schedule_action_delete_result

        out["deletes"] = (
            capo_medialive.types.batch_schedule_action_delete_result._deserialize_json(
                data["deletes"]
            )
        )
    return out
