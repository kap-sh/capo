"""Generated from Smithy shape ``com.amazonaws.assurance#ListAssessmentAnnotationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.annotation_list
    import capo_assurance.types.pagination_token


class ListAssessmentAnnotationsOutput(TypedDict, closed=True):
    annotations: "capo_assurance.types.annotation_list.AnnotationList"
    """<p>The list of annotation summaries returned by the request.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAssessmentAnnotationsOutput:
    out: ListAssessmentAnnotationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("annotations") is not None:
        import capo_assurance.types.annotation_list

        out["annotations"] = capo_assurance.types.annotation_list._deserialize_cbor(
            data["annotations"]
        )
    else:
        out["annotations"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
