"""Generated from Smithy shape ``com.amazonaws.codecommit#BatchGetRepositoriesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.batch_get_repositories_errors_list
    import capo_codecommit.types.repository_metadata_list
    import capo_codecommit.types.repository_not_found_list


class BatchGetRepositoriesOutput(TypedDict, closed=True):
    repositories: NotRequired[
        "capo_codecommit.types.repository_metadata_list.RepositoryMetadataList"
    ]
    """<p>A list of repositories returned by the batch get repositories operation.</p>"""
    repositories_not_found: NotRequired[
        "capo_codecommit.types.repository_not_found_list.RepositoryNotFoundList"
    ]
    """<p>Returns a list of repository names for which information could not be found.</p>"""
    errors: NotRequired[
        "capo_codecommit.types.batch_get_repositories_errors_list.BatchGetRepositoriesErrorsList"
    ]
    """<p>Returns information about any errors returned when attempting to retrieve information about the repositories.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetRepositoriesOutput:
    out: BatchGetRepositoriesOutput = {}  # type: ignore[typeddict-item]
    if data.get("repositories") is not None:
        import capo_codecommit.types.repository_metadata_list

        out["repositories"] = (
            capo_codecommit.types.repository_metadata_list._deserialize_aws_json_1_1(
                data["repositories"]
            )
        )
    if data.get("repositoriesNotFound") is not None:
        import capo_codecommit.types.repository_not_found_list

        out["repositories_not_found"] = (
            capo_codecommit.types.repository_not_found_list._deserialize_aws_json_1_1(
                data["repositoriesNotFound"]
            )
        )
    if data.get("errors") is not None:
        import capo_codecommit.types.batch_get_repositories_errors_list

        out["errors"] = (
            capo_codecommit.types.batch_get_repositories_errors_list._deserialize_aws_json_1_1(
                data["errors"]
            )
        )
    return out
