"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#NodeCategorySet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.node_category

NodeCategorySet: TypeAlias = list[
    "capo_cloudwatchomni.types.node_category.NodeCategory"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NodeCategorySet) -> list:
    import capo_cloudwatchomni.types.node_category

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.node_category._serialize_cbor(item))
    return out
