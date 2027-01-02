"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#ListPipelinesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.id
    import capo_elastic_transcoder.types.pipelines


class ListPipelinesResponse(TypedDict, closed=True):
    pipelines: NotRequired["capo_elastic_transcoder.types.pipelines.Pipelines"]
    """<p>An array of <code>Pipeline</code> objects.</p>"""
    next_page_token: NotRequired["capo_elastic_transcoder.types.id.Id"]
    """<p>A value that you use to access the second and subsequent pages of results, if any. When the pipelines fit on one page or when you've reached the last page of results, the value of <code>NextPageToken</code> is <code>null</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPipelinesResponse:
    out: ListPipelinesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Pipelines") is not None:
        import capo_elastic_transcoder.types.pipelines

        out["pipelines"] = capo_elastic_transcoder.types.pipelines._deserialize_json(
            data["Pipelines"]
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
