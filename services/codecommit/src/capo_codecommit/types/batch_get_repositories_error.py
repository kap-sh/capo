"""Generated from Smithy shape ``com.amazonaws.codecommit#BatchGetRepositoriesError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.batch_get_repositories_error_code_enum
    import capo_codecommit.types.error_message
    import capo_codecommit.types.repository_id
    import capo_codecommit.types.repository_name


class BatchGetRepositoriesError(TypedDict, closed=True):
    repository_id: NotRequired["capo_codecommit.types.repository_id.RepositoryId"]
    """<p>The ID of a repository that either could not be found or was not in a valid state.</p>"""
    repository_name: NotRequired["capo_codecommit.types.repository_name.RepositoryName"]
    """<p>The name of a repository that either could not be found or was not in a valid state.</p>"""
    error_code: NotRequired[
        "capo_codecommit.types.batch_get_repositories_error_code_enum.BatchGetRepositoriesErrorCodeEnum"
    ]
    """<p>An error code that specifies the type of failure.</p>"""
    error_message: NotRequired["capo_codecommit.types.error_message.ErrorMessage"]
    """<p>An error message that provides detail about why the repository either was not found or was not in a valid state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetRepositoriesError:
    out: BatchGetRepositoriesError = {}  # type: ignore[typeddict-item]
    if data.get("repositoryId") is not None:
        out["repository_id"] = data["repositoryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("errorCode") is not None:
        import capo_codecommit.types.batch_get_repositories_error_code_enum

        out["error_code"] = (
            capo_codecommit.types.batch_get_repositories_error_code_enum._deserialize_aws_json_1_1(
                data["errorCode"]
            )
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
