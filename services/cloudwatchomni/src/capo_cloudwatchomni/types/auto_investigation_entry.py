"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AutoInvestigationEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.arn
    import capo_cloudwatchomni.types.observation_severity


class AutoInvestigationEntry(TypedDict, closed=True):
    integration_arn: "capo_cloudwatchomni.types.arn.Arn"
    """The ARN of an active AWS DevOps Agent integration in the account and Region of the configuration. At most 1011 characters, the AWS-wide ARN limit."""
    minimum_severity: NotRequired[
        "capo_cloudwatchomni.types.observation_severity.ObservationSeverity"
    ]
    """The lowest observation severity that starts an investigation. An investigation starts only for an observation whose severity, ranked LOW below MEDIUM below HIGH, is at or above this value. In a PutIntelligenceConfiguration request, an entry for the stored entry's integration sent without this member keeps the stored value. A new entry, or an entry for another integration, sent without it gets HIGH, so only HIGH observations start an investigation. GetIntelligenceConfiguration and the PutIntelligenceConfiguration output always show the value in effect, HIGH for an entry stored without one."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AutoInvestigationEntry) -> dict:
    out: dict = {}
    out["integrationArn"] = value["integration_arn"]
    if "minimum_severity" in value:
        import capo_cloudwatchomni.types.observation_severity

        out["minimumSeverity"] = (
            capo_cloudwatchomni.types.observation_severity._serialize_cbor(
                value["minimum_severity"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> AutoInvestigationEntry:
    out: AutoInvestigationEntry = {}  # type: ignore[typeddict-item]
    if data.get("integrationArn") is not None:
        out["integration_arn"] = data["integrationArn"]
    else:
        out["integration_arn"] = ""
    if data.get("minimumSeverity") is not None:
        import capo_cloudwatchomni.types.observation_severity

        out["minimum_severity"] = (
            capo_cloudwatchomni.types.observation_severity._deserialize_cbor(
                data["minimumSeverity"]
            )
        )
    return out
