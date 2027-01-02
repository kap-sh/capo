"""Generated from Smithy shape ``com.amazonaws.securityagent#AzureDevOpsRepositoryResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.azure_dev_ops_organization
    import capo_securityagent.types.provider_resource_name


class AzureDevOpsRepositoryResource(TypedDict, closed=True):
    name: "capo_securityagent.types.provider_resource_name.ProviderResourceName"
    organization: (
        "capo_securityagent.types.azure_dev_ops_organization.AzureDevOpsOrganization"
    )
    """<p>The name of the Azure DevOps organization that owns the repository.</p>"""
    project: NotRequired["str"]
    """<p>The name of the Azure DevOps project that contains the repository.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AzureDevOpsRepositoryResource) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["organization"] = value["organization"]
    if "project" in value:
        out["project"] = value["project"]
    return out
