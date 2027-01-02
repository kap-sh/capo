"""Generated from Smithy shape ``com.amazonaws.securityhub#DeleteProviderDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_resource_id
    import capo_securityhub.types.client_token


class DeleteProviderDeploymentRequest(TypedDict, closed=True):
    deployment_id: (
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    )
    """<p>The identifier of the provider deployment to delete.</p>"""
    client_token: NotRequired["capo_securityhub.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteProviderDeploymentRequest) -> dict:
    out: dict = {}
    return out
