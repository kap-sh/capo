"""Generated from Smithy shape ``com.amazonaws.inspector2#CodeRepositoryDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_repository_integration_arn
    import capo_inspector2.types.code_repository_project_name
    import capo_inspector2.types.code_repository_provider_type


class CodeRepositoryDetails(TypedDict, closed=True):
    project_name: NotRequired[
        "capo_inspector2.types.code_repository_project_name.CodeRepositoryProjectName"
    ]
    """<p>The name of the project in the code repository.</p>"""
    integration_arn: NotRequired[
        "capo_inspector2.types.code_repository_integration_arn.CodeRepositoryIntegrationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the code security integration associated with the repository.</p>"""
    provider_type: NotRequired[
        "capo_inspector2.types.code_repository_provider_type.CodeRepositoryProviderType"
    ]
    """<p>The type of repository provider (such as GitHub, GitLab, etc.).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeRepositoryDetails:
    out: CodeRepositoryDetails = {}  # type: ignore[typeddict-item]
    if data.get("projectName") is not None:
        out["project_name"] = data["projectName"]
    if data.get("integrationArn") is not None:
        out["integration_arn"] = data["integrationArn"]
    if data.get("providerType") is not None:
        out["provider_type"] = data["providerType"]
    return out
