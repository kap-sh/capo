"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ConfigurationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.configuration_summary

ConfigurationsList: TypeAlias = list[
    "capo_ssm_quicksetup.types.configuration_summary.ConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationsList:
    import capo_ssm_quicksetup.types.configuration_summary

    out: ConfigurationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_quicksetup.types.configuration_summary._deserialize_json(item)
        )
    return out
