"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListSourceUploadsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.next_token
    import capo_amplifygen3.types.source_upload_summary_list


class ListSourceUploadsResponse(TypedDict, closed=True):
    source_uploads: (
        "capo_amplifygen3.types.source_upload_summary_list.SourceUploadSummaryList"
    )
    """<p>The source uploads.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSourceUploadsResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.source_upload_summary_list

    out["SourceUploads"] = (
        capo_amplifygen3.types.source_upload_summary_list.serialize_json(
            value["source_uploads"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListSourceUploadsResponse:
    out: ListSourceUploadsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SourceUploads") is not None:
        import capo_amplifygen3.types.source_upload_summary_list

        out["source_uploads"] = (
            capo_amplifygen3.types.source_upload_summary_list.deserialize_json(
                data["SourceUploads"]
            )
        )
    else:
        out["source_uploads"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
