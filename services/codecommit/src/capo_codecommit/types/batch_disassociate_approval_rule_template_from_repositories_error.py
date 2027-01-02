"""Generated from Smithy shape ``com.amazonaws.codecommit#BatchDisassociateApprovalRuleTemplateFromRepositoriesError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.error_code
    import capo_codecommit.types.error_message
    import capo_codecommit.types.repository_name


class BatchDisassociateApprovalRuleTemplateFromRepositoriesError(
    TypedDict, closed=True
):
    repository_name: NotRequired["capo_codecommit.types.repository_name.RepositoryName"]
    """<p>The name of the repository where the association with the template was not able to be removed.</p>"""
    error_code: NotRequired["capo_codecommit.types.error_code.ErrorCode"]
    """<p>An error code that specifies whether the repository name was not valid or not found.</p>"""
    error_message: NotRequired["capo_codecommit.types.error_message.ErrorMessage"]
    """<p>An error message that provides details about why the repository name was either not found or not valid.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> BatchDisassociateApprovalRuleTemplateFromRepositoriesError:
    out: BatchDisassociateApprovalRuleTemplateFromRepositoriesError = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
