"""Generated from Smithy shape ``com.amazonaws.coda#ListAccessGroupsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.access_group_summary_list
    import capo_coda.types.next_token


class ListAccessGroupsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token to pass to the next request. This member is present only when more results are available.</p>"""
    access_groups: "capo_coda.types.access_group_summary_list.AccessGroupSummaryList"
    """<p>A list of access groups.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListAccessGroupsOutput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    import capo_coda.types.access_group_summary_list

    out["AccessGroups"] = (
        capo_coda.types.access_group_summary_list.serialize_aws_json_1_0(
            value["access_groups"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListAccessGroupsOutput:
    out: ListAccessGroupsOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("AccessGroups") is not None:
        import capo_coda.types.access_group_summary_list

        out["access_groups"] = (
            capo_coda.types.access_group_summary_list.deserialize_aws_json_1_0(
                data["AccessGroups"]
            )
        )
    else:
        out["access_groups"] = []
    return out
