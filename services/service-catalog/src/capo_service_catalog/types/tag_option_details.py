"""Generated from Smithy shape ``com.amazonaws.servicecatalog#TagOptionDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.tag_option_detail

TagOptionDetails: TypeAlias = list[
    "capo_service_catalog.types.tag_option_detail.TagOptionDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TagOptionDetails:
    import capo_service_catalog.types.tag_option_detail

    out: TagOptionDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.tag_option_detail._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TagOptionDetails:
    import capo_service_catalog.types.tag_option_detail

    out: TagOptionDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_service_catalog.types.tag_option_detail._deserialize_cbor(item))
    return out
