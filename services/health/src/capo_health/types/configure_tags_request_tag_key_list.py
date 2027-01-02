"""Generated from Smithy shape ``com.amazonaws.health#ConfigureTagsRequestTagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.configure_tags_tag_key

ConfigureTagsRequestTagKeyList: TypeAlias = list[
    "capo_health.types.configure_tags_tag_key.ConfigureTagsTagKey"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConfigureTagsRequestTagKeyList) -> list:
    import capo_health.types.configure_tags_tag_key

    out: list = []
    for item in value:
        out.append(
            capo_health.types.configure_tags_tag_key._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConfigureTagsRequestTagKeyList) -> list:
    import capo_health.types.configure_tags_tag_key

    out: list = []
    for item in value:
        out.append(capo_health.types.configure_tags_tag_key._serialize_cbor(item))
    return out
