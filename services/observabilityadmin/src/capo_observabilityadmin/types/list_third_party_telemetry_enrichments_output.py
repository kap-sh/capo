"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ListThirdPartyTelemetryEnrichmentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.next_token
    import capo_observabilityadmin.types.third_party_telemetry_enrichment_summaries


class ListThirdPartyTelemetryEnrichmentsOutput(TypedDict, closed=True):
    telemetry_enrichments: NotRequired[
        "capo_observabilityadmin.types.third_party_telemetry_enrichment_summaries.ThirdPartyTelemetryEnrichmentSummaries"
    ]
    """<p>The enrichments in your account and Region.</p>"""
    next_token: NotRequired["capo_observabilityadmin.types.next_token.NextToken"]
    """<p>A token to resume pagination of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListThirdPartyTelemetryEnrichmentsOutput:
    out: ListThirdPartyTelemetryEnrichmentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("TelemetryEnrichments") is not None:
        import capo_observabilityadmin.types.third_party_telemetry_enrichment_summaries

        out["telemetry_enrichments"] = (
            capo_observabilityadmin.types.third_party_telemetry_enrichment_summaries._deserialize_json(
                data["TelemetryEnrichments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
