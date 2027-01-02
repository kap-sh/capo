"""Generated from Smithy shape ``com.amazonaws.applicationsignals#DeleteInstrumentationConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_signals.types.dynamic_instrumentation_signal_type
    import capo_application_signals.types.instrumentation_type
    import capo_application_signals.types.location_identifier


class DeleteInstrumentationConfigurationRequest(TypedDict, closed=True):
    instrumentation_type: (
        "capo_application_signals.types.instrumentation_type.InstrumentationType"
    )
    """Type of instrumentation configuration (BREAKPOINT or PROBE). Required to identify the configuration to delete."""
    service: "str"
    """Service name for the instrumentation configuration."""
    environment: "str"
    """Environment name for the instrumentation configuration."""
    signal_type: "capo_application_signals.types.dynamic_instrumentation_signal_type.DynamicInstrumentationSignalType"
    """Signal type for the instrumentation configuration."""
    location_identifier: (
        "capo_application_signals.types.location_identifier.LocationIdentifier"
    )
    """Location identifier - either full code location or a pre-computed hash."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteInstrumentationConfigurationRequest) -> dict:
    out: dict = {}
    import capo_application_signals.types.instrumentation_type

    out["InstrumentationType"] = (
        capo_application_signals.types.instrumentation_type._serialize_json(
            value["instrumentation_type"]
        )
    )
    out["Service"] = value["service"]
    out["Environment"] = value["environment"]
    import capo_application_signals.types.dynamic_instrumentation_signal_type

    out["SignalType"] = (
        capo_application_signals.types.dynamic_instrumentation_signal_type._serialize_json(
            value["signal_type"]
        )
    )
    import capo_application_signals.types.location_identifier

    out["LocationIdentifier"] = (
        capo_application_signals.types.location_identifier._serialize_json(
            value["location_identifier"]
        )
    )
    return out
