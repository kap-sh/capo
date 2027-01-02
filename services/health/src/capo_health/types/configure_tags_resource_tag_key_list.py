"""Generated from Smithy shape ``com.amazonaws.health#ConfigureTagsResourceTagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.resource_tag_key

ConfigureTagsResourceTagKeyList: TypeAlias = list[
    "capo_health.types.resource_tag_key.ResourceTagKey"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConfigureTagsResourceTagKeyList:
    import capo_health.types.resource_tag_key

    out: ConfigureTagsResourceTagKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.resource_tag_key._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ConfigureTagsResourceTagKeyList:
    import capo_health.types.resource_tag_key

    out: ConfigureTagsResourceTagKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.resource_tag_key._deserialize_cbor(item))
    return out
