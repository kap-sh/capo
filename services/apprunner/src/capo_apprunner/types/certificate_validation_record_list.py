"""Generated from Smithy shape ``com.amazonaws.apprunner#CertificateValidationRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apprunner.types.certificate_validation_record

CertificateValidationRecordList: TypeAlias = list[
    "capo_apprunner.types.certificate_validation_record.CertificateValidationRecord"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CertificateValidationRecordList:
    import capo_apprunner.types.certificate_validation_record

    out: CertificateValidationRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apprunner.types.certificate_validation_record._deserialize_aws_json_1_0(
                item
            )
        )
    return out
