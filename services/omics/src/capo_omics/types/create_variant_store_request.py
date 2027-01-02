"""Generated from Smithy shape ``com.amazonaws.omics#CreateVariantStoreRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.description
    import capo_omics.types.reference_item
    import capo_omics.types.sse_config
    import capo_omics.types.store_name
    import capo_omics.types.tag_map


class CreateVariantStoreRequest(TypedDict, closed=True):
    reference: "capo_omics.types.reference_item.ReferenceItem"
    """<p>The genome reference for the store's variants.</p>"""
    name: NotRequired["capo_omics.types.store_name.StoreName"]
    """<p>A name for the store.</p>"""
    description: NotRequired["capo_omics.types.description.Description"]
    """<p>A description for the store.</p>"""
    tags: NotRequired["capo_omics.types.tag_map.TagMap"]
    """<p>Tags for the store.</p>"""
    sse_config: NotRequired["capo_omics.types.sse_config.SseConfig"]
    """<p>Server-side encryption (SSE) settings for the store.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateVariantStoreRequest) -> dict:
    out: dict = {}
    import capo_omics.types.reference_item

    out["reference"] = capo_omics.types.reference_item._serialize_json(
        value["reference"]
    )
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "tags" in value:
        import capo_omics.types.tag_map

        out["tags"] = capo_omics.types.tag_map._serialize_json(value["tags"])
    if "sse_config" in value:
        import capo_omics.types.sse_config

        out["sseConfig"] = capo_omics.types.sse_config._serialize_json(
            value["sse_config"]
        )
    return out
