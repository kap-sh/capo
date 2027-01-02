"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#ListFragmentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.fragment_list
    import capo_kinesis_video_archived_media.types.next_token


class ListFragmentsOutput(TypedDict, closed=True):
    fragments: NotRequired[
        "capo_kinesis_video_archived_media.types.fragment_list.FragmentList"
    ]
    """<p>A list of archived <a>Fragment</a> objects from the stream that meet the selector criteria. Results are in no specific order, even across pages.</p>"""
    next_token: NotRequired[
        "capo_kinesis_video_archived_media.types.next_token.NextToken"
    ]
    """<p>If the returned list is truncated, the operation returns this token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFragmentsOutput:
    out: ListFragmentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Fragments") is not None:
        import capo_kinesis_video_archived_media.types.fragment_list

        out["fragments"] = (
            capo_kinesis_video_archived_media.types.fragment_list._deserialize_json(
                data["Fragments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
