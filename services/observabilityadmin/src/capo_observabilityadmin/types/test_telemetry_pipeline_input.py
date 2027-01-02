"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#TestTelemetryPipelineInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.records
    import capo_observabilityadmin.types.signal_type
    import capo_observabilityadmin.types.telemetry_pipeline_configuration


class TestTelemetryPipelineInput(TypedDict, closed=True):
    records: "capo_observabilityadmin.types.records.Records"
    """<p>The sample records to process through the pipeline configuration for testing purposes.</p>"""
    configuration: "capo_observabilityadmin.types.telemetry_pipeline_configuration.TelemetryPipelineConfiguration"
    """<p>The pipeline configuration to test with the provided sample records.</p>"""
    signal_type: NotRequired["capo_observabilityadmin.types.signal_type.SignalType"]
    """<p>The type of telemetry signal to test. If not specified, defaults to log processing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TestTelemetryPipelineInput) -> dict:
    out: dict = {}
    import capo_observabilityadmin.types.records

    out["Records"] = capo_observabilityadmin.types.records._serialize_json(
        value["records"]
    )
    import capo_observabilityadmin.types.telemetry_pipeline_configuration

    out["Configuration"] = (
        capo_observabilityadmin.types.telemetry_pipeline_configuration._serialize_json(
            value["configuration"]
        )
    )
    if "signal_type" in value:
        import capo_observabilityadmin.types.signal_type

        out["SignalType"] = capo_observabilityadmin.types.signal_type._serialize_json(
            value["signal_type"]
        )
    return out
