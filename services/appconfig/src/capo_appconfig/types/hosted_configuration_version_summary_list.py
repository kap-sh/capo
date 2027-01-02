"""Generated from Smithy shape ``com.amazonaws.appconfig#HostedConfigurationVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.hosted_configuration_version_summary

HostedConfigurationVersionSummaryList: TypeAlias = list[
    "capo_appconfig.types.hosted_configuration_version_summary.HostedConfigurationVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HostedConfigurationVersionSummaryList:
    import capo_appconfig.types.hosted_configuration_version_summary

    out: HostedConfigurationVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appconfig.types.hosted_configuration_version_summary._deserialize_json(
                item
            )
        )
    return out
