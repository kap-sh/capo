"""Generated from Smithy shape ``com.amazonaws.acm#InventoryCertificateTypeGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.inventory_certificate_type_group

InventoryCertificateTypeGroupList: TypeAlias = list[
    "capo_acm.types.inventory_certificate_type_group.InventoryCertificateTypeGroup"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryCertificateTypeGroupList) -> list:
    import capo_acm.types.inventory_certificate_type_group

    out: list = []
    for item in value:
        out.append(
            capo_acm.types.inventory_certificate_type_group.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> InventoryCertificateTypeGroupList:
    import capo_acm.types.inventory_certificate_type_group

    out: InventoryCertificateTypeGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm.types.inventory_certificate_type_group.deserialize_aws_json_1_1(
                item
            )
        )
    return out
