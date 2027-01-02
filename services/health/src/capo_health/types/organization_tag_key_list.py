"""Generated from Smithy shape ``com.amazonaws.health#OrganizationTagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.organization_tag_key

OrganizationTagKeyList: TypeAlias = list[
    "capo_health.types.organization_tag_key.OrganizationTagKey"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OrganizationTagKeyList:
    import capo_health.types.organization_tag_key

    out: OrganizationTagKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_health.types.organization_tag_key._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OrganizationTagKeyList:
    import capo_health.types.organization_tag_key

    out: OrganizationTagKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.organization_tag_key._deserialize_cbor(item))
    return out
