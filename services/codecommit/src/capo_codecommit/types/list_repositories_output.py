"""Generated from Smithy shape ``com.amazonaws.codecommit#ListRepositoriesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.next_token
    import capo_codecommit.types.repository_name_id_pair_list


class ListRepositoriesOutput(TypedDict, closed=True):
    repositories: NotRequired[
        "capo_codecommit.types.repository_name_id_pair_list.RepositoryNameIdPairList"
    ]
    """<p>Lists the repositories called by the list repositories operation.</p>"""
    next_token: NotRequired["capo_codecommit.types.next_token.NextToken"]
    """<p>An enumeration token that allows the operation to batch the results of the operation. Batch sizes are 1,000 for list repository operations. When the client sends the token back to CodeCommit, another page of 1,000 records is retrieved.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRepositoriesOutput:
    out: ListRepositoriesOutput = {}  # type: ignore[typeddict-item]
    if data.get("repositories") is not None:
        import capo_codecommit.types.repository_name_id_pair_list

        out["repositories"] = (
            capo_codecommit.types.repository_name_id_pair_list._deserialize_aws_json_1_1(
                data["repositories"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
