"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ContactTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.contact_type

ContactTypeList: TypeAlias = list[
    "capo_marketplace_agreement.types.contact_type.ContactType"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ContactTypeList:
    import capo_marketplace_agreement.types.contact_type

    out: ContactTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.contact_type._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ContactTypeList:
    import capo_marketplace_agreement.types.contact_type

    out: ContactTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.contact_type._deserialize_cbor(item)
        )
    return out
