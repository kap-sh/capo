"""Generated from Smithy shape ``com.amazonaws.appconfig#InvalidConfigurationDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.invalid_configuration_detail

InvalidConfigurationDetailList: TypeAlias = list[
    "capo_appconfig.types.invalid_configuration_detail.InvalidConfigurationDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InvalidConfigurationDetailList:
    import capo_appconfig.types.invalid_configuration_detail

    out: InvalidConfigurationDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appconfig.types.invalid_configuration_detail._deserialize_json(item)
        )
    return out
