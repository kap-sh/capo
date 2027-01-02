"""Generated from Smithy shape ``com.amazonaws.directoryservice#AssessmentReport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.assessment_validations
    import capo_directory_service.types.ip_addr


class AssessmentReport(TypedDict, closed=True):
    domain_controller_ip: NotRequired["capo_directory_service.types.ip_addr.IpAddr"]
    """<p>The IP address of the domain controller that was tested during the assessment.</p>"""
    validations: NotRequired[
        "capo_directory_service.types.assessment_validations.AssessmentValidations"
    ]
    """<p>A list of validation results for different test categories performed against this domain controller.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssessmentReport:
    out: AssessmentReport = {}  # type: ignore[typeddict-item]
    if data.get("DomainControllerIp") is not None:
        out["domain_controller_ip"] = data["DomainControllerIp"]
    if data.get("Validations") is not None:
        import capo_directory_service.types.assessment_validations

        out["validations"] = (
            capo_directory_service.types.assessment_validations._deserialize_aws_json_1_1(
                data["Validations"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssessmentReport:
    out: AssessmentReport = {}  # type: ignore[typeddict-item]
    if data.get("DomainControllerIp") is not None:
        out["domain_controller_ip"] = data["DomainControllerIp"]
    if data.get("Validations") is not None:
        import capo_directory_service.types.assessment_validations

        out["validations"] = (
            capo_directory_service.types.assessment_validations._deserialize_cbor(
                data["Validations"]
            )
        )
    return out
