"""Generated from Smithy shape ``com.amazonaws.cloudtrail#PublicKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.public_key

PublicKeyList: TypeAlias = list["capo_cloudtrail.types.public_key.PublicKey"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PublicKeyList:
    import capo_cloudtrail.types.public_key

    out: PublicKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.public_key._deserialize_aws_json_1_1(item))
    return out
