"""Generated from Smithy shape ``com.amazonaws.memorydb#UntagResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.tag_list


class UntagResourceResponse(TypedDict, closed=True):
    tag_list: NotRequired["capo_memorydb.types.tag_list.TagList"]
    """<p>The list of tags removed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UntagResourceResponse:
    out: UntagResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("TagList") is not None:
        import capo_memorydb.types.tag_list

        out["tag_list"] = capo_memorydb.types.tag_list._deserialize_aws_json_1_1(
            data["TagList"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UntagResourceResponse:
    out: UntagResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("TagList") is not None:
        import capo_memorydb.types.tag_list

        out["tag_list"] = capo_memorydb.types.tag_list._deserialize_cbor(
            data["TagList"]
        )
    return out
