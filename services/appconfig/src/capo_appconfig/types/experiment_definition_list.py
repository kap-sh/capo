"""Generated from Smithy shape ``com.amazonaws.appconfig#ExperimentDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.experiment_definition_summary

ExperimentDefinitionList: TypeAlias = list[
    "capo_appconfig.types.experiment_definition_summary.ExperimentDefinitionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentDefinitionList:
    import capo_appconfig.types.experiment_definition_summary

    out: ExperimentDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appconfig.types.experiment_definition_summary._deserialize_json(item)
        )
    return out
