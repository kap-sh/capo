"""Generated from Smithy shape ``com.amazonaws.applicationsignals#BurnRateConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.burn_rate_configuration

BurnRateConfigurations: TypeAlias = list[
    "capo_application_signals.types.burn_rate_configuration.BurnRateConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BurnRateConfigurations) -> list:
    import capo_application_signals.types.burn_rate_configuration

    out: list = []
    for item in value:
        out.append(
            capo_application_signals.types.burn_rate_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> BurnRateConfigurations:
    import capo_application_signals.types.burn_rate_configuration

    out: BurnRateConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.burn_rate_configuration._deserialize_json(
                item
            )
        )
    return out
