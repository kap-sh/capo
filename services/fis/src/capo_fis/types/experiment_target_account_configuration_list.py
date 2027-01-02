"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTargetAccountConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_target_account_configuration_summary

ExperimentTargetAccountConfigurationList: TypeAlias = list[
    "capo_fis.types.experiment_target_account_configuration_summary.ExperimentTargetAccountConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentTargetAccountConfigurationList:
    import capo_fis.types.experiment_target_account_configuration_summary

    out: ExperimentTargetAccountConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fis.types.experiment_target_account_configuration_summary._deserialize_json(
                item
            )
        )
    return out
