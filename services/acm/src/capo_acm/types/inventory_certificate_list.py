"""Generated from Smithy shape ``com.amazonaws.acm#InventoryCertificateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.inventory_certificate

InventoryCertificateList: TypeAlias = list[
    "capo_acm.types.inventory_certificate.InventoryCertificate"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryCertificateList) -> list:
    import capo_acm.types.inventory_certificate

    out: list = []
    for item in value:
        out.append(capo_acm.types.inventory_certificate.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> InventoryCertificateList:
    import capo_acm.types.inventory_certificate

    out: InventoryCertificateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.inventory_certificate.deserialize_aws_json_1_1(item))
    return out
