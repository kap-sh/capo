"""Generated from Smithy shape ``com.amazonaws.health#ResourceTagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.resource_tag_key

ResourceTagKeyList: TypeAlias = list[
    "capo_health.types.resource_tag_key.ResourceTagKey"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceTagKeyList:
    import capo_health.types.resource_tag_key

    out: ResourceTagKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.resource_tag_key._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ResourceTagKeyList:
    import capo_health.types.resource_tag_key

    out: ResourceTagKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.resource_tag_key._deserialize_cbor(item))
    return out
