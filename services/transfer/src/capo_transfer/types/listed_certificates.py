"""Generated from Smithy shape ``com.amazonaws.transfer#ListedCertificates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.listed_certificate

ListedCertificates: TypeAlias = list[
    "capo_transfer.types.listed_certificate.ListedCertificate"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListedCertificates:
    import capo_transfer.types.listed_certificate

    out: ListedCertificates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transfer.types.listed_certificate._deserialize_aws_json_1_1(item)
        )
    return out
