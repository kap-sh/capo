"""Generated from Smithy shape ``com.amazonaws.iot#SbomValidationResultSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.file_name
    import capo_iot.types.sbom_validation_error_code
    import capo_iot.types.sbom_validation_error_message
    import capo_iot.types.sbom_validation_result


class SbomValidationResultSummary(TypedDict, closed=True):
    file_name: NotRequired["capo_iot.types.file_name.FileName"]
    """<p>The name of the SBOM file.</p>"""
    validation_result: NotRequired[
        "capo_iot.types.sbom_validation_result.SbomValidationResult"
    ]
    """<p>The end result of the SBOM validation.</p>"""
    error_code: NotRequired[
        "capo_iot.types.sbom_validation_error_code.SbomValidationErrorCode"
    ]
    """<p>The <code>errorCode</code> representing the validation failure error if the SBOM validation failed.</p>"""
    error_message: NotRequired[
        "capo_iot.types.sbom_validation_error_message.SbomValidationErrorMessage"
    ]
    """<p>The <code>errorMessage</code> representing the validation failure error if the SBOM validation failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SbomValidationResultSummary:
    out: SbomValidationResultSummary = {}  # type: ignore[typeddict-item]
    if data.get("fileName") is not None:
        out["file_name"] = data["fileName"]
    if data.get("validationResult") is not None:
        import capo_iot.types.sbom_validation_result

        out["validation_result"] = (
            capo_iot.types.sbom_validation_result._deserialize_json(
                data["validationResult"]
            )
        )
    if data.get("errorCode") is not None:
        import capo_iot.types.sbom_validation_error_code

        out["error_code"] = capo_iot.types.sbom_validation_error_code._deserialize_json(
            data["errorCode"]
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
