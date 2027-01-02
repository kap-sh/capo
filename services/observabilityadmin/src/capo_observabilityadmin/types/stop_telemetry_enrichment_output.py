"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#StopTelemetryEnrichmentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.telemetry_enrichment_status


class StopTelemetryEnrichmentOutput(TypedDict, closed=True):
    status: NotRequired[
        "capo_observabilityadmin.types.telemetry_enrichment_status.TelemetryEnrichmentStatus"
    ]
    """<p> The status of the resource tags for telemetry feature after the stop operation (<code>Running</code>, <code>Stopped</code>, or <code>Impaired</code>). </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StopTelemetryEnrichmentOutput:
    out: StopTelemetryEnrichmentOutput = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_observabilityadmin.types.telemetry_enrichment_status

        out["status"] = (
            capo_observabilityadmin.types.telemetry_enrichment_status._deserialize_json(
                data["Status"]
            )
        )
    return out
