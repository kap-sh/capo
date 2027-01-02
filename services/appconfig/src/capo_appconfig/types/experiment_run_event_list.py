"""Generated from Smithy shape ``com.amazonaws.appconfig#ExperimentRunEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.experiment_run_event

ExperimentRunEventList: TypeAlias = list[
    "capo_appconfig.types.experiment_run_event.ExperimentRunEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentRunEventList:
    import capo_appconfig.types.experiment_run_event

    out: ExperimentRunEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.experiment_run_event._deserialize_json(item))
    return out
