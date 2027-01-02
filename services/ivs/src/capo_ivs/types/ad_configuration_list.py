"""Generated from Smithy shape ``com.amazonaws.ivs#AdConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.ad_configuration_summary

AdConfigurationList: TypeAlias = list[
    "capo_ivs.types.ad_configuration_summary.AdConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AdConfigurationList:
    import capo_ivs.types.ad_configuration_summary

    out: AdConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.ad_configuration_summary._deserialize_json(item))
    return out
