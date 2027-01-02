"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ConfigurationManagerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.configuration_manager_summary

ConfigurationManagerList: TypeAlias = list[
    "capo_ssm_quicksetup.types.configuration_manager_summary.ConfigurationManagerSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationManagerList:
    import capo_ssm_quicksetup.types.configuration_manager_summary

    out: ConfigurationManagerList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_quicksetup.types.configuration_manager_summary._deserialize_json(
                item
            )
        )
    return out
