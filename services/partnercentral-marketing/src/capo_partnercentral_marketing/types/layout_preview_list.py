"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#LayoutPreviewList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.layout_preview

LayoutPreviewList: TypeAlias = list[
    "capo_partnercentral_marketing.types.layout_preview.LayoutPreview"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LayoutPreviewList:
    import capo_partnercentral_marketing.types.layout_preview

    out: LayoutPreviewList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_marketing.types.layout_preview._deserialize_cbor(item)
        )
    return out
