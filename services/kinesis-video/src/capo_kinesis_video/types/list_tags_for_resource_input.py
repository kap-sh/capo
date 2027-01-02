"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.next_token
    import capo_kinesis_video.types.resource_arn


class ListTagsForResourceInput(TypedDict, closed=True):
    next_token: NotRequired["capo_kinesis_video.types.next_token.NextToken"]
    """<p>If you specify this parameter and the result of a <code>ListTagsForResource</code> call is truncated, the response includes a token that you can use in the next request to fetch the next batch of tags. </p>"""
    resource_arn: "capo_kinesis_video.types.resource_arn.ResourceARN"
    """<p>The Amazon Resource Name (ARN) of the signaling channel for which you want to list tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    out["ResourceARN"] = value["resource_arn"]
    return out
