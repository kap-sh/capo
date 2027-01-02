"""Generated from Smithy shape ``com.amazonaws.wafv2#AsnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.asn

AsnList: TypeAlias = list["capo_wafv2.types.asn.ASN"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AsnList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AsnList:
    return [item for item in data if item is not None]
