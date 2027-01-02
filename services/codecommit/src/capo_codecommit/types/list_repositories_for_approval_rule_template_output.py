"""Generated from Smithy shape ``com.amazonaws.codecommit#ListRepositoriesForApprovalRuleTemplateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.next_token
    import capo_codecommit.types.repository_name_list


class ListRepositoriesForApprovalRuleTemplateOutput(TypedDict, closed=True):
    repository_names: NotRequired[
        "capo_codecommit.types.repository_name_list.RepositoryNameList"
    ]
    """<p>A list of repository names that are associated with the specified approval rule template.</p>"""
    next_token: NotRequired["capo_codecommit.types.next_token.NextToken"]
    """<p>An enumeration token that allows the operation to batch the next results of the operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListRepositoriesForApprovalRuleTemplateOutput:
    out: ListRepositoriesForApprovalRuleTemplateOutput = {}  # type: ignore[typeddict-item]
    if data.get("repositoryNames") is not None:
        import capo_codecommit.types.repository_name_list

        out["repository_names"] = (
            capo_codecommit.types.repository_name_list._deserialize_aws_json_1_1(
                data["repositoryNames"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
