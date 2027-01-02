"""Generated from Smithy shape ``com.amazonaws.codecommit#ListBranchesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.branch_name_list
    import capo_codecommit.types.next_token


class ListBranchesOutput(TypedDict, closed=True):
    branches: NotRequired["capo_codecommit.types.branch_name_list.BranchNameList"]
    """<p>The list of branch names.</p>"""
    next_token: NotRequired["capo_codecommit.types.next_token.NextToken"]
    """<p>An enumeration token that returns the batch of the results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListBranchesOutput:
    out: ListBranchesOutput = {}  # type: ignore[typeddict-item]
    if data.get("branches") is not None:
        import capo_codecommit.types.branch_name_list

        out["branches"] = (
            capo_codecommit.types.branch_name_list._deserialize_aws_json_1_1(
                data["branches"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
