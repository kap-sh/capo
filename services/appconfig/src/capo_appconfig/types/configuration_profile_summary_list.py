"""Generated from Smithy shape ``com.amazonaws.appconfig#ConfigurationProfileSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.configuration_profile_summary

ConfigurationProfileSummaryList: TypeAlias = list[
    "capo_appconfig.types.configuration_profile_summary.ConfigurationProfileSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationProfileSummaryList:
    import capo_appconfig.types.configuration_profile_summary

    out: ConfigurationProfileSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appconfig.types.configuration_profile_summary._deserialize_json(item)
        )
    return out
