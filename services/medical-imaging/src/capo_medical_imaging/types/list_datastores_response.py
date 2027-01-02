"""Generated from Smithy shape ``com.amazonaws.medicalimaging#ListDatastoresResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.datastore_summaries
    import capo_medical_imaging.types.next_token


class ListDatastoresResponse(TypedDict, closed=True):
    datastore_summaries: NotRequired[
        "capo_medical_imaging.types.datastore_summaries.DatastoreSummaries"
    ]
    """<p>The list of summaries of data stores.</p>"""
    next_token: NotRequired["capo_medical_imaging.types.next_token.NextToken"]
    """<p>The pagination token used to retrieve the list of data stores on the next page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDatastoresResponse:
    out: ListDatastoresResponse = {}  # type: ignore[typeddict-item]
    if data.get("datastoreSummaries") is not None:
        import capo_medical_imaging.types.datastore_summaries

        out["datastore_summaries"] = (
            capo_medical_imaging.types.datastore_summaries._deserialize_json(
                data["datastoreSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
