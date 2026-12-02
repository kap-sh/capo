"""Generated from Smithy shape ``com.amazonaws.elbproxy#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.tag_map


class ListTagsForResourceOutput(TypedDict, closed=True):
    tags: NotRequired["capo_elb_proxy.types.tag_map.TagMap"]
    """The tags for the resource."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListTagsForResourceOutput) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_elb_proxy.types.tag_map

        out["tags"] = capo_elb_proxy.types.tag_map.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_elb_proxy.types.tag_map

        out["tags"] = capo_elb_proxy.types.tag_map.deserialize_cbor(data["tags"])
    return out
