"""Generated from Smithy shape ``com.amazonaws.auditmanager#ValidateAssessmentReportIntegrityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.boolean
    import capo_auditmanager.types.string
    import capo_auditmanager.types.validation_errors


class ValidateAssessmentReportIntegrityResponse(TypedDict, closed=True):
    signature_valid: NotRequired["capo_auditmanager.types.boolean.Boolean"]
    """<p> Specifies whether the signature key is valid. </p>"""
    signature_algorithm: NotRequired["capo_auditmanager.types.string.String"]
    """<p> The signature algorithm that's used to code sign the assessment report file. </p>"""
    signature_date_time: NotRequired["capo_auditmanager.types.string.String"]
    """<p> The date and time signature that specifies when the assessment report was created. </p>"""
    signature_key_id: NotRequired["capo_auditmanager.types.string.String"]
    """<p> The unique identifier for the validation signature key. </p>"""
    validation_errors: NotRequired[
        "capo_auditmanager.types.validation_errors.ValidationErrors"
    ]
    """<p> Represents any errors that occurred when validating the assessment report. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidateAssessmentReportIntegrityResponse:
    out: ValidateAssessmentReportIntegrityResponse = {}  # type: ignore[typeddict-item]
    if data.get("signatureValid") is not None:
        out["signature_valid"] = data["signatureValid"]
    if data.get("signatureAlgorithm") is not None:
        out["signature_algorithm"] = data["signatureAlgorithm"]
    if data.get("signatureDateTime") is not None:
        out["signature_date_time"] = data["signatureDateTime"]
    if data.get("signatureKeyId") is not None:
        out["signature_key_id"] = data["signatureKeyId"]
    if data.get("validationErrors") is not None:
        import capo_auditmanager.types.validation_errors

        out["validation_errors"] = (
            capo_auditmanager.types.validation_errors._deserialize_json(
                data["validationErrors"]
            )
        )
    return out
