"""Generated from Smithy shape ``com.amazonaws.assurance#ListPermissionSetAssignmentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.pagination_token
    import capo_assurance.types.permission_set_assignment_list


class ListPermissionSetAssignmentsOutput(TypedDict, closed=True):
    assignments: "capo_assurance.types.permission_set_assignment_list.PermissionSetAssignmentList"
    """<p>The list of permission set assignments.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListPermissionSetAssignmentsOutput:
    out: ListPermissionSetAssignmentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("assignments") is not None:
        import capo_assurance.types.permission_set_assignment_list

        out["assignments"] = (
            capo_assurance.types.permission_set_assignment_list._deserialize_cbor(
                data["assignments"]
            )
        )
    else:
        out["assignments"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
