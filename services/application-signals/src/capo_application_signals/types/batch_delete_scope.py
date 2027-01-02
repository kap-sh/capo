"""Generated from Smithy shape ``com.amazonaws.applicationsignals#BatchDeleteScope``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_signals.types.instrumentation_type


class BatchDeleteScope(TypedDict, closed=True):
    service: "str"
    """Service name for the instrumentation configurations."""
    environment: "str"
    """Environment identifier for the instrumentation configurations."""
    instrumentation_type: (
        "capo_application_signals.types.instrumentation_type.InstrumentationType"
    )
    """Instrumentation type: BREAKPOINT or PROBE."""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeleteScope) -> dict:
    out: dict = {}
    out["Service"] = value["service"]
    out["Environment"] = value["environment"]
    import capo_application_signals.types.instrumentation_type

    out["InstrumentationType"] = (
        capo_application_signals.types.instrumentation_type._serialize_json(
            value["instrumentation_type"]
        )
    )
    return out
