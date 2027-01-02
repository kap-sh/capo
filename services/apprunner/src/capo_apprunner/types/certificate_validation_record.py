"""Generated from Smithy shape ``com.amazonaws.apprunner#CertificateValidationRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.certificate_validation_record_status
    import capo_apprunner.types.string


class CertificateValidationRecord(TypedDict, closed=True):
    name: NotRequired["capo_apprunner.types.string.String"]
    """<p>The certificate CNAME record name.</p>"""
    type: NotRequired["capo_apprunner.types.string.String"]
    """<p>The record type, always <code>CNAME</code>.</p>"""
    value: NotRequired["capo_apprunner.types.string.String"]
    """<p>The certificate CNAME record value.</p>"""
    status: NotRequired[
        "capo_apprunner.types.certificate_validation_record_status.CertificateValidationRecordStatus"
    ]
    """<p>The current state of the certificate CNAME record validation. It should change to <code>SUCCESS</code> after App Runner completes validation with your DNS.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CertificateValidationRecord:
    out: CertificateValidationRecord = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Status") is not None:
        import capo_apprunner.types.certificate_validation_record_status

        out["status"] = (
            capo_apprunner.types.certificate_validation_record_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    return out
