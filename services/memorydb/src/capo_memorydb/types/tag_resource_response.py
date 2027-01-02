"""Generated from Smithy shape ``com.amazonaws.memorydb#TagResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.tag_list


class TagResourceResponse(TypedDict, closed=True):
    tag_list: NotRequired["capo_memorydb.types.tag_list.TagList"]
    """<p>A list of tags as key-value pairs.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TagResourceResponse:
    out: TagResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("TagList") is not None:
        import capo_memorydb.types.tag_list

        out["tag_list"] = capo_memorydb.types.tag_list._deserialize_aws_json_1_1(
            data["TagList"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> TagResourceResponse:
    out: TagResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("TagList") is not None:
        import capo_memorydb.types.tag_list

        out["tag_list"] = capo_memorydb.types.tag_list._deserialize_cbor(
            data["TagList"]
        )
    return out
