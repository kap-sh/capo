"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ListAssignmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.assignment_summary_list
    import capo_kiro_admin.types.base64_encoded_pagination_token


class ListAssignmentsResponse(TypedDict, closed=True):
    assignments: "capo_kiro_admin.types.assignment_summary_list.AssignmentSummaryList"
    """The users and groups assigned to a Kiro subscription tier or to the credit pool, according to `assignmentCategory`."""
    next_token: NotRequired[
        "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
    ]
    """The token to use in a later request to get the next page of results. Absent when there are no more results."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListAssignmentsResponse:
    out: ListAssignmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("assignments") is not None:
        import capo_kiro_admin.types.assignment_summary_list

        out["assignments"] = (
            capo_kiro_admin.types.assignment_summary_list._deserialize_aws_json_1_0(
                data["assignments"]
            )
        )
    else:
        out["assignments"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAssignmentsResponse:
    out: ListAssignmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("assignments") is not None:
        import capo_kiro_admin.types.assignment_summary_list

        out["assignments"] = (
            capo_kiro_admin.types.assignment_summary_list._deserialize_cbor(
                data["assignments"]
            )
        )
    else:
        out["assignments"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
