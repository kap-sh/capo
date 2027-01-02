"""Generated from Smithy shape ``com.amazonaws.quicksight#ForecastConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.forecast_configuration

ForecastConfigurationList: TypeAlias = list[
    "capo_quicksight.types.forecast_configuration.ForecastConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ForecastConfigurationList) -> list:
    import capo_quicksight.types.forecast_configuration

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.forecast_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ForecastConfigurationList:
    import capo_quicksight.types.forecast_configuration

    out: ForecastConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.forecast_configuration._deserialize_json(item))
    return out
