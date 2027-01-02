"""Generated from Smithy shape ``com.amazonaws.proton#AccountSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.repository_branch
    import capo_proton.types.role_arn_or_empty_string


class AccountSettings(TypedDict, closed=True):
    pipeline_service_role_arn: NotRequired[
        "capo_proton.types.role_arn_or_empty_string.RoleArnOrEmptyString"
    ]
    """<p>The Amazon Resource Name (ARN) of the service role you want to use for provisioning pipelines. Assumed by Proton for Amazon Web Services-managed provisioning, and by customer-owned automation for self-managed provisioning.</p>"""
    pipeline_provisioning_repository: NotRequired[
        "capo_proton.types.repository_branch.RepositoryBranch"
    ]
    """<p>The linked repository for pipeline provisioning. Required if you have environments configured for self-managed provisioning with services that include pipelines. A linked repository is a repository that has been registered with Proton. For more information, see <a>CreateRepository</a>.</p>"""
    pipeline_codebuild_role_arn: NotRequired[
        "capo_proton.types.role_arn_or_empty_string.RoleArnOrEmptyString"
    ]
    """<p>The Amazon Resource Name (ARN) of the service role that Proton uses for provisioning pipelines. Proton assumes this role for CodeBuild-based provisioning.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AccountSettings:
    out: AccountSettings = {}  # type: ignore[typeddict-item]
    if data.get("pipelineServiceRoleArn") is not None:
        out["pipeline_service_role_arn"] = data["pipelineServiceRoleArn"]
    if data.get("pipelineProvisioningRepository") is not None:
        import capo_proton.types.repository_branch

        out["pipeline_provisioning_repository"] = (
            capo_proton.types.repository_branch._deserialize_aws_json_1_0(
                data["pipelineProvisioningRepository"]
            )
        )
    if data.get("pipelineCodebuildRoleArn") is not None:
        out["pipeline_codebuild_role_arn"] = data["pipelineCodebuildRoleArn"]
    return out
