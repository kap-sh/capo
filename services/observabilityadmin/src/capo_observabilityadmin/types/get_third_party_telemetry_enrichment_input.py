"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#GetThirdPartyTelemetryEnrichmentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.third_party_telemetry_enrichment_identifier


class GetThirdPartyTelemetryEnrichmentInput(TypedDict, closed=True):
    telemetry_enrichment_identifier: "capo_observabilityadmin.types.third_party_telemetry_enrichment_identifier.ThirdPartyTelemetryEnrichmentIdentifier"
    """<p>The identifier of the enrichment to return. You can specify one of the following:</p> <ul> <li> <p>The name of the enrichment.</p> </li> <li> <p>The Amazon Resource Name (ARN) of the enrichment.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetThirdPartyTelemetryEnrichmentInput) -> dict:
    out: dict = {}
    out["TelemetryEnrichmentIdentifier"] = value["telemetry_enrichment_identifier"]
    return out
