"""Generated from Smithy shape ``com.amazonaws.lightsail#KeyPairList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.key_pair

KeyPairList: TypeAlias = list["capo_lightsail.types.key_pair.KeyPair"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> KeyPairList:
    import capo_lightsail.types.key_pair

    out: KeyPairList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.key_pair._deserialize_aws_json_1_1(item))
    return out
