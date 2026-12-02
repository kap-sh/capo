"""Generated from Smithy shape ``com.amazonaws.assurance#ListControlGroupsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_group_summary_list
    import capo_assurance.types.pagination_token


class ListControlGroupsOutput(TypedDict, closed=True):
    control_groups: (
        "capo_assurance.types.control_group_summary_list.ControlGroupSummaryList"
    )
    """<p>The control groups in the framework version, for this page of results.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListControlGroupsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.control_group_summary_list

    out["controlGroups"] = (
        capo_assurance.types.control_group_summary_list.serialize_cbor(
            value["control_groups"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListControlGroupsOutput:
    out: ListControlGroupsOutput = {}  # type: ignore[typeddict-item]
    if data.get("controlGroups") is not None:
        import capo_assurance.types.control_group_summary_list

        out["control_groups"] = (
            capo_assurance.types.control_group_summary_list.deserialize_cbor(
                data["controlGroups"]
            )
        )
    else:
        out["control_groups"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
