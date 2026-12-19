"""Generated from Smithy shape ``com.amazonaws.continuum#PrevalidationSignal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.artifact_citation
    import capo_continuum.types.artifact_text
    import capo_continuum.types.issue_artifact_producer_name
    import capo_continuum.types.signal_computation
    import capo_continuum.types.signal_confidence_reasoning
    import capo_continuum.types.signal_dimension
    import capo_continuum.types.signal_exploitability
    import capo_continuum.types.signal_impact_dimensions
    import capo_continuum.types.signal_preconditions
    import capo_continuum.types.signal_strength
    import capo_continuum.types.validation_confidence


class PrevalidationSignal(TypedDict, closed=True):
    subject_ref: NotRequired["capo_continuum.types.artifact_citation.ArtifactCitation"]
    """<p>The subject Ref.</p>"""
    dimension: NotRequired["capo_continuum.types.signal_dimension.SignalDimension"]
    """<p>The dimension.</p>"""
    signal_strength: NotRequired["capo_continuum.types.signal_strength.SignalStrength"]
    """<p>The signal Strength.</p>"""
    conclusion: NotRequired["capo_continuum.types.artifact_text.ArtifactText"]
    """<p>The conclusion.</p>"""
    producer_id: NotRequired[
        "capo_continuum.types.issue_artifact_producer_name.IssueArtifactProducerName"
    ]
    """<p>The identifier of the producer.</p>"""
    producer_version: NotRequired[
        "capo_continuum.types.artifact_citation.ArtifactCitation"
    ]
    """<p>The producer Version.</p>"""
    confidence: NotRequired[
        "capo_continuum.types.validation_confidence.ValidationConfidence"
    ]
    """<p>The confidence.</p>"""
    confidence_reasoning: NotRequired[
        "capo_continuum.types.signal_confidence_reasoning.SignalConfidenceReasoning"
    ]
    """<p>A producer's structured rationale for a signal's confidence.</p>"""
    computed: NotRequired["capo_continuum.types.signal_computation.SignalComputation"]
    """<p>Deterministic values the producer computed from its assessment, as distinct from the assessment itself.</p>"""
    preconditions: NotRequired[
        "capo_continuum.types.signal_preconditions.SignalPreconditions"
    ]
    """<p>The four preconditions a likelihood signal assessed.</p>"""
    impact_dimensions: NotRequired[
        "capo_continuum.types.signal_impact_dimensions.SignalImpactDimensions"
    ]
    """<p>The three impact dimensions an impact signal assessed. The computed impact band is derived from attackerGains and blastRadius, then shifted by targetValue.</p>"""
    exploitability: NotRequired[
        "capo_continuum.types.signal_exploitability.SignalExploitability"
    ]
    """<p>What validation established about exploitability, as summarized onto the scoring signal derived from it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrevalidationSignal) -> dict:
    out: dict = {}
    if "subject_ref" in value:
        out["subjectRef"] = value["subject_ref"]
    if "dimension" in value:
        import capo_continuum.types.signal_dimension

        out["dimension"] = capo_continuum.types.signal_dimension.serialize_json(
            value["dimension"]
        )
    if "signal_strength" in value:
        import capo_continuum.types.signal_strength

        out["signalStrength"] = capo_continuum.types.signal_strength.serialize_json(
            value["signal_strength"]
        )
    if "conclusion" in value:
        out["conclusion"] = value["conclusion"]
    if "producer_id" in value:
        out["producerId"] = value["producer_id"]
    if "producer_version" in value:
        out["producerVersion"] = value["producer_version"]
    if "confidence" in value:
        out["confidence"] = (
            "NaN"
            if value["confidence"] != value["confidence"]
            else "Infinity"
            if value["confidence"] == float("inf")
            else "-Infinity"
            if value["confidence"] == float("-inf")
            else value["confidence"]
        )
    if "confidence_reasoning" in value:
        import capo_continuum.types.signal_confidence_reasoning

        out["confidenceReasoning"] = (
            capo_continuum.types.signal_confidence_reasoning.serialize_json(
                value["confidence_reasoning"]
            )
        )
    if "computed" in value:
        import capo_continuum.types.signal_computation

        out["computed"] = capo_continuum.types.signal_computation.serialize_json(
            value["computed"]
        )
    if "preconditions" in value:
        import capo_continuum.types.signal_preconditions

        out["preconditions"] = capo_continuum.types.signal_preconditions.serialize_json(
            value["preconditions"]
        )
    if "impact_dimensions" in value:
        import capo_continuum.types.signal_impact_dimensions

        out["impactDimensions"] = (
            capo_continuum.types.signal_impact_dimensions.serialize_json(
                value["impact_dimensions"]
            )
        )
    if "exploitability" in value:
        import capo_continuum.types.signal_exploitability

        out["exploitability"] = (
            capo_continuum.types.signal_exploitability.serialize_json(
                value["exploitability"]
            )
        )
    return out


def deserialize_json(data: dict) -> PrevalidationSignal:
    out: PrevalidationSignal = {}  # type: ignore[typeddict-item]
    if data.get("subjectRef") is not None:
        out["subject_ref"] = data["subjectRef"]
    if data.get("dimension") is not None:
        import capo_continuum.types.signal_dimension

        out["dimension"] = capo_continuum.types.signal_dimension.deserialize_json(
            data["dimension"]
        )
    if data.get("signalStrength") is not None:
        import capo_continuum.types.signal_strength

        out["signal_strength"] = capo_continuum.types.signal_strength.deserialize_json(
            data["signalStrength"]
        )
    if data.get("conclusion") is not None:
        out["conclusion"] = data["conclusion"]
    if data.get("producerId") is not None:
        out["producer_id"] = data["producerId"]
    if data.get("producerVersion") is not None:
        out["producer_version"] = data["producerVersion"]
    if data.get("confidence") is not None:
        out["confidence"] = float(data["confidence"])
    if data.get("confidenceReasoning") is not None:
        import capo_continuum.types.signal_confidence_reasoning

        out["confidence_reasoning"] = (
            capo_continuum.types.signal_confidence_reasoning.deserialize_json(
                data["confidenceReasoning"]
            )
        )
    if data.get("computed") is not None:
        import capo_continuum.types.signal_computation

        out["computed"] = capo_continuum.types.signal_computation.deserialize_json(
            data["computed"]
        )
    if data.get("preconditions") is not None:
        import capo_continuum.types.signal_preconditions

        out["preconditions"] = (
            capo_continuum.types.signal_preconditions.deserialize_json(
                data["preconditions"]
            )
        )
    if data.get("impactDimensions") is not None:
        import capo_continuum.types.signal_impact_dimensions

        out["impact_dimensions"] = (
            capo_continuum.types.signal_impact_dimensions.deserialize_json(
                data["impactDimensions"]
            )
        )
    if data.get("exploitability") is not None:
        import capo_continuum.types.signal_exploitability

        out["exploitability"] = (
            capo_continuum.types.signal_exploitability.deserialize_json(
                data["exploitability"]
            )
        )
    return out
