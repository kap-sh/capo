"""Generated from Smithy shape ``com.amazonaws.continuum#FindingValidation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.finding_blocking_reason
    import capo_continuum.types.finding_description
    import capo_continuum.types.finding_evidence_list
    import capo_continuum.types.finding_severity_adjustment
    import capo_continuum.types.finding_string_list
    import capo_continuum.types.finding_verdict


class FindingValidation(TypedDict, closed=True):
    verdict: "capo_continuum.types.finding_verdict.FindingVerdict"
    """<p>A validator's conclusion about whether a finding is real.</p>"""
    blocking_reason: NotRequired[
        "capo_continuum.types.finding_blocking_reason.FindingBlockingReason"
    ]
    """<p>Why a validator rejected a finding. NONE accompanies a true positive.</p>"""
    confidence: NotRequired["float"]
    """<p>The confidence.</p>"""
    rationale: NotRequired[
        "capo_continuum.types.finding_description.FindingDescription"
    ]
    """<p>The rationale.</p>"""
    severity_adjustment: NotRequired[
        "capo_continuum.types.finding_severity_adjustment.FindingSeverityAdjustment"
    ]
    """<p>A validator's severity conclusion. UNCHANGED means the producer's reported severity stands.</p>"""
    mitigating_controls: NotRequired[
        "capo_continuum.types.finding_string_list.FindingStringList"
    ]
    """<p>The mitigating Controls.</p>"""
    preconditions: NotRequired[
        "capo_continuum.types.finding_string_list.FindingStringList"
    ]
    """<p>The preconditions.</p>"""
    evidence: NotRequired[
        "capo_continuum.types.finding_evidence_list.FindingEvidenceList"
    ]
    """<p>The evidence.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FindingValidation) -> dict:
    out: dict = {}
    import capo_continuum.types.finding_verdict

    out["verdict"] = capo_continuum.types.finding_verdict.serialize_json(
        value["verdict"]
    )
    if "blocking_reason" in value:
        import capo_continuum.types.finding_blocking_reason

        out["blockingReason"] = (
            capo_continuum.types.finding_blocking_reason.serialize_json(
                value["blocking_reason"]
            )
        )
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
    if "rationale" in value:
        out["rationale"] = value["rationale"]
    if "severity_adjustment" in value:
        import capo_continuum.types.finding_severity_adjustment

        out["severityAdjustment"] = (
            capo_continuum.types.finding_severity_adjustment.serialize_json(
                value["severity_adjustment"]
            )
        )
    if "mitigating_controls" in value:
        import capo_continuum.types.finding_string_list

        out["mitigatingControls"] = (
            capo_continuum.types.finding_string_list.serialize_json(
                value["mitigating_controls"]
            )
        )
    if "preconditions" in value:
        import capo_continuum.types.finding_string_list

        out["preconditions"] = capo_continuum.types.finding_string_list.serialize_json(
            value["preconditions"]
        )
    if "evidence" in value:
        import capo_continuum.types.finding_evidence_list

        out["evidence"] = capo_continuum.types.finding_evidence_list.serialize_json(
            value["evidence"]
        )
    return out


def deserialize_json(data: dict) -> FindingValidation:
    out: FindingValidation = {}  # type: ignore[typeddict-item]
    if data.get("verdict") is not None:
        import capo_continuum.types.finding_verdict

        out["verdict"] = capo_continuum.types.finding_verdict.deserialize_json(
            data["verdict"]
        )
    else:
        import typing

        out["verdict"] = typing.cast(
            "capo_continuum.types.finding_verdict.FindingVerdict", ""
        )
    if data.get("blockingReason") is not None:
        import capo_continuum.types.finding_blocking_reason

        out["blocking_reason"] = (
            capo_continuum.types.finding_blocking_reason.deserialize_json(
                data["blockingReason"]
            )
        )
    if data.get("confidence") is not None:
        out["confidence"] = float(data["confidence"])
    if data.get("rationale") is not None:
        out["rationale"] = data["rationale"]
    if data.get("severityAdjustment") is not None:
        import capo_continuum.types.finding_severity_adjustment

        out["severity_adjustment"] = (
            capo_continuum.types.finding_severity_adjustment.deserialize_json(
                data["severityAdjustment"]
            )
        )
    if data.get("mitigatingControls") is not None:
        import capo_continuum.types.finding_string_list

        out["mitigating_controls"] = (
            capo_continuum.types.finding_string_list.deserialize_json(
                data["mitigatingControls"]
            )
        )
    if data.get("preconditions") is not None:
        import capo_continuum.types.finding_string_list

        out["preconditions"] = (
            capo_continuum.types.finding_string_list.deserialize_json(
                data["preconditions"]
            )
        )
    if data.get("evidence") is not None:
        import capo_continuum.types.finding_evidence_list

        out["evidence"] = capo_continuum.types.finding_evidence_list.deserialize_json(
            data["evidence"]
        )
    return out
