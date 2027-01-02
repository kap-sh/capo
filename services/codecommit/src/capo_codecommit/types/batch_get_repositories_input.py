"""Generated from Smithy shape ``com.amazonaws.codecommit#BatchGetRepositoriesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.repository_name_list


class BatchGetRepositoriesInput(TypedDict, closed=True):
    repository_names: "capo_codecommit.types.repository_name_list.RepositoryNameList"
    """<p>The names of the repositories to get information about.</p> <note> <p>The length constraint limit is for each string in the array. The array itself can be empty.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetRepositoriesInput) -> dict:
    out: dict = {}
    import capo_codecommit.types.repository_name_list

    out["repositoryNames"] = (
        capo_codecommit.types.repository_name_list._serialize_aws_json_1_1(
            value["repository_names"]
        )
    )
    return out
