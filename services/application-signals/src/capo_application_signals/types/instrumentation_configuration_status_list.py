"""Generated from Smithy shape ``com.amazonaws.applicationsignals#InstrumentationConfigurationStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.instrumentation_configuration_status_report

InstrumentationConfigurationStatusList: TypeAlias = list[
    "capo_application_signals.types.instrumentation_configuration_status_report.InstrumentationConfigurationStatusReport"
]


# --- restJson1 ser/de ---
def _serialize_json(value: InstrumentationConfigurationStatusList) -> list:
    import capo_application_signals.types.instrumentation_configuration_status_report

    out: list = []
    for item in value:
        out.append(
            capo_application_signals.types.instrumentation_configuration_status_report._serialize_json(
                item
            )
        )
    return out
