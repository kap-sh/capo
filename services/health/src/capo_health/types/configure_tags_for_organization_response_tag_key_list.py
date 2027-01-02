"""Generated from Smithy shape ``com.amazonaws.health#ConfigureTagsForOrganizationResponseTagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.organization_tag_key

ConfigureTagsForOrganizationResponseTagKeyList: TypeAlias = list[
    "capo_health.types.organization_tag_key.OrganizationTagKey"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> ConfigureTagsForOrganizationResponseTagKeyList:
    import capo_health.types.organization_tag_key

    out: ConfigureTagsForOrganizationResponseTagKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_health.types.organization_tag_key._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ConfigureTagsForOrganizationResponseTagKeyList:
    import capo_health.types.organization_tag_key

    out: ConfigureTagsForOrganizationResponseTagKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.organization_tag_key._deserialize_cbor(item))
    return out
