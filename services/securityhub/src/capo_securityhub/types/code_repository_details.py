"""Generated from Smithy shape ``com.amazonaws.securityhub#CodeRepositoryDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class CodeRepositoryDetails(TypedDict, closed=True):
    provider_type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The type of repository provider. </p>"""
    project_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The name of the project in the code repository. </p>"""
    code_security_integration_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The Amazon Resource Name (ARN) of the code security integration associated with the repository. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CodeRepositoryDetails) -> dict:
    out: dict = {}
    if "provider_type" in value:
        out["ProviderType"] = value["provider_type"]
    if "project_name" in value:
        out["ProjectName"] = value["project_name"]
    if "code_security_integration_arn" in value:
        out["CodeSecurityIntegrationArn"] = value["code_security_integration_arn"]
    return out


def _deserialize_json(data: dict) -> CodeRepositoryDetails:
    out: CodeRepositoryDetails = {}  # type: ignore[typeddict-item]
    if data.get("ProviderType") is not None:
        out["provider_type"] = data["ProviderType"]
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    if data.get("CodeSecurityIntegrationArn") is not None:
        out["code_security_integration_arn"] = data["CodeSecurityIntegrationArn"]
    return out
