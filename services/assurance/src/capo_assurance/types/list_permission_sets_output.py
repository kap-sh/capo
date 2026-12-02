"""Generated from Smithy shape ``com.amazonaws.assurance#ListPermissionSetsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.pagination_token
    import capo_assurance.types.permission_set_summary_list


class ListPermissionSetsOutput(TypedDict, closed=True):
    permission_sets: (
        "capo_assurance.types.permission_set_summary_list.PermissionSetSummaryList"
    )
    """<p>The list of permission sets.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListPermissionSetsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.permission_set_summary_list

    out["permissionSets"] = (
        capo_assurance.types.permission_set_summary_list.serialize_cbor(
            value["permission_sets"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListPermissionSetsOutput:
    out: ListPermissionSetsOutput = {}  # type: ignore[typeddict-item]
    if data.get("permissionSets") is not None:
        import capo_assurance.types.permission_set_summary_list

        out["permission_sets"] = (
            capo_assurance.types.permission_set_summary_list.deserialize_cbor(
                data["permissionSets"]
            )
        )
    else:
        out["permission_sets"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
