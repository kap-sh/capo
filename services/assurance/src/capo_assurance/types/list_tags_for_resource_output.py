"""Generated from Smithy shape ``com.amazonaws.assurance#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.tag_list


class ListTagsForResourceOutput(TypedDict, closed=True):
    tags: NotRequired["capo_assurance.types.tag_list.TagList"]
    """<p>The tags attached to the resource, as key-value pairs.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListTagsForResourceOutput) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_assurance.types.tag_list

        out["tags"] = capo_assurance.types.tag_list.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_assurance.types.tag_list

        out["tags"] = capo_assurance.types.tag_list.deserialize_cbor(data["tags"])
    return out
