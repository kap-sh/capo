"""Generated from Smithy shape ``com.amazonaws.codecommit#BatchGetCommitsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.commit_ids_input_list
    import capo_codecommit.types.repository_name


class BatchGetCommitsInput(TypedDict, closed=True):
    commit_ids: "capo_codecommit.types.commit_ids_input_list.CommitIdsInputList"
    """<p>The full commit IDs of the commits to get information about.</p> <note> <p>You must supply the full SHA IDs of each commit. You cannot use shortened SHA IDs.</p> </note>"""
    repository_name: "capo_codecommit.types.repository_name.RepositoryName"
    """<p>The name of the repository that contains the commits.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetCommitsInput) -> dict:
    out: dict = {}
    import capo_codecommit.types.commit_ids_input_list

    out["commitIds"] = (
        capo_codecommit.types.commit_ids_input_list._serialize_aws_json_1_1(
            value["commit_ids"]
        )
    )
    out["repositoryName"] = value["repository_name"]
    return out
