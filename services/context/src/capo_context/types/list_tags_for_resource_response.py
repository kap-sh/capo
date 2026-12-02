"""Generated from Smithy shape ``com.amazonaws.context#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: "capo_context.types.tag_map.TagMap"
    """<p>The resource's tags, including any <code>aws:</code> system tags. Empty when the resource has no tags.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListTagsForResourceResponse) -> dict:
    out: dict = {}
    import capo_context.types.tag_map

    out["tags"] = capo_context.types.tag_map.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.deserialize_cbor(data["tags"])
    else:
        out["tags"] = {}
    return out
