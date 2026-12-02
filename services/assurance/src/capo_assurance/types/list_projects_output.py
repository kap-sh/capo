"""Generated from Smithy shape ``com.amazonaws.assurance#ListProjectsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.pagination_token
    import capo_assurance.types.project_summary_list


class ListProjectsOutput(TypedDict, closed=True):
    projects: NotRequired[
        "capo_assurance.types.project_summary_list.ProjectSummaryList"
    ]
    """<p>The list of projects.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListProjectsOutput) -> dict:
    out: dict = {}
    if "projects" in value:
        import capo_assurance.types.project_summary_list

        out["projects"] = capo_assurance.types.project_summary_list.serialize_cbor(
            value["projects"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListProjectsOutput:
    out: ListProjectsOutput = {}  # type: ignore[typeddict-item]
    if data.get("projects") is not None:
        import capo_assurance.types.project_summary_list

        out["projects"] = capo_assurance.types.project_summary_list.deserialize_cbor(
            data["projects"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
