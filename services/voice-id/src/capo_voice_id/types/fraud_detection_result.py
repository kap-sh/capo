"""Generated from Smithy shape ``com.amazonaws.voiceid#FraudDetectionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.fraud_detection_configuration
    import capo_voice_id.types.fraud_detection_decision
    import capo_voice_id.types.fraud_detection_reasons
    import capo_voice_id.types.fraud_risk_details
    import capo_voice_id.types.timestamp
    import capo_voice_id.types.unique_id_large


class FraudDetectionResult(TypedDict, closed=True):
    fraud_detection_result_id: NotRequired[
        "capo_voice_id.types.unique_id_large.UniqueIdLarge"
    ]
    """<p>The unique identifier for this fraud detection result. Given there can be multiple fraud detections for a given session, this field helps in identifying if the returned result is from previous streaming activity or a new result. Note that in the absence of any new streaming activity or risk threshold changes, Voice ID always returns cached Fraud Detection result for this API.</p>"""
    audio_aggregation_started_at: NotRequired["capo_voice_id.types.timestamp.Timestamp"]
    """<p>A timestamp of when audio aggregation started for this fraud detection result.</p>"""
    audio_aggregation_ended_at: NotRequired["capo_voice_id.types.timestamp.Timestamp"]
    """<p>A timestamp of when audio aggregation ended for this fraud detection result.</p>"""
    configuration: NotRequired[
        "capo_voice_id.types.fraud_detection_configuration.FraudDetectionConfiguration"
    ]
    """<p>The <code>FraudDetectionConfiguration</code> used to generate this fraud detection result.</p>"""
    decision: NotRequired[
        "capo_voice_id.types.fraud_detection_decision.FraudDetectionDecision"
    ]
    """<p>The fraud detection decision produced by Voice ID, processed against the current session state and streamed audio of the speaker.</p>"""
    reasons: NotRequired[
        "capo_voice_id.types.fraud_detection_reasons.FraudDetectionReasons"
    ]
    """<p>The reason speaker was flagged by the fraud detection system. This is only be populated if fraud detection Decision is <code>HIGH_RISK</code>, and the following possible values: <code>KNOWN_FRAUDSTER</code> and <code>VOICE_SPOOFING</code>.</p>"""
    risk_details: NotRequired["capo_voice_id.types.fraud_risk_details.FraudRiskDetails"]
    """<p>Details about each risk analyzed for this speaker. Currently, this contains KnownFraudsterRisk and VoiceSpoofingRisk details.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> FraudDetectionResult:
    out: FraudDetectionResult = {}  # type: ignore[typeddict-item]
    if data.get("FraudDetectionResultId") is not None:
        out["fraud_detection_result_id"] = data["FraudDetectionResultId"]
    if data.get("AudioAggregationStartedAt") is not None:
        import capo_voice_id.types.timestamp

        out["audio_aggregation_started_at"] = (
            capo_voice_id.types.timestamp._deserialize_aws_json_1_0(
                data["AudioAggregationStartedAt"]
            )
        )
    if data.get("AudioAggregationEndedAt") is not None:
        import capo_voice_id.types.timestamp

        out["audio_aggregation_ended_at"] = (
            capo_voice_id.types.timestamp._deserialize_aws_json_1_0(
                data["AudioAggregationEndedAt"]
            )
        )
    if data.get("Configuration") is not None:
        import capo_voice_id.types.fraud_detection_configuration

        out["configuration"] = (
            capo_voice_id.types.fraud_detection_configuration._deserialize_aws_json_1_0(
                data["Configuration"]
            )
        )
    if data.get("Decision") is not None:
        out["decision"] = data["Decision"]
    if data.get("Reasons") is not None:
        import capo_voice_id.types.fraud_detection_reasons

        out["reasons"] = (
            capo_voice_id.types.fraud_detection_reasons._deserialize_aws_json_1_0(
                data["Reasons"]
            )
        )
    if data.get("RiskDetails") is not None:
        import capo_voice_id.types.fraud_risk_details

        out["risk_details"] = (
            capo_voice_id.types.fraud_risk_details._deserialize_aws_json_1_0(
                data["RiskDetails"]
            )
        )
    return out
