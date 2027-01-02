"""Generated from Smithy shape ``com.amazonaws.transfer#CertificateIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.certificate_id

CertificateIds: TypeAlias = list["capo_transfer.types.certificate_id.CertificateId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificateIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> CertificateIds:
    return [item for item in data if item is not None]
