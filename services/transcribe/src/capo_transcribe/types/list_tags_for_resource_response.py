"""Generated from Smithy shape ``com.amazonaws.transcribe#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.tag_list
    import capo_transcribe.types.transcribe_arn


class ListTagsForResourceResponse(TypedDict, closed=True):
    resource_arn: NotRequired["capo_transcribe.types.transcribe_arn.TranscribeArn"]
    """<p>The Amazon Resource Name (ARN) specified in your request.</p>"""
    tags: NotRequired["capo_transcribe.types.tag_list.TagList"]
    """<p>Lists all tags associated with the given transcription job, vocabulary, model, or resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Tags") is not None:
        import capo_transcribe.types.tag_list

        out["tags"] = capo_transcribe.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Tags") is not None:
        import capo_transcribe.types.tag_list

        out["tags"] = capo_transcribe.types.tag_list._deserialize_cbor(data["Tags"])
    return out
