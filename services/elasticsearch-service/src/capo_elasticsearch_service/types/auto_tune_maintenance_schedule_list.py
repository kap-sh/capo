"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#AutoTuneMaintenanceScheduleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.auto_tune_maintenance_schedule

AutoTuneMaintenanceScheduleList: TypeAlias = list[
    "capo_elasticsearch_service.types.auto_tune_maintenance_schedule.AutoTuneMaintenanceSchedule"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutoTuneMaintenanceScheduleList) -> list:
    import capo_elasticsearch_service.types.auto_tune_maintenance_schedule

    out: list = []
    for item in value:
        out.append(
            capo_elasticsearch_service.types.auto_tune_maintenance_schedule._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AutoTuneMaintenanceScheduleList:
    import capo_elasticsearch_service.types.auto_tune_maintenance_schedule

    out: AutoTuneMaintenanceScheduleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.auto_tune_maintenance_schedule._deserialize_json(
                item
            )
        )
    return out
