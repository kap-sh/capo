"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#ReferenceMaterialList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.reference_material

ReferenceMaterialList: TypeAlias = list[
    "capo_partnercentral_marketing.types.reference_material.ReferenceMaterial"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ReferenceMaterialList:
    import capo_partnercentral_marketing.types.reference_material

    out: ReferenceMaterialList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_marketing.types.reference_material._deserialize_cbor(
                item
            )
        )
    return out
