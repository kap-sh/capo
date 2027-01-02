"""Generated from Smithy shape ``com.amazonaws.securityagent#AzureDevOpsRepositoryMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.access_type
    import capo_securityagent.types.azure_dev_ops_organization
    import capo_securityagent.types.provider_resource_id
    import capo_securityagent.types.provider_resource_name


class AzureDevOpsRepositoryMetadata(TypedDict, closed=True):
    name: "capo_securityagent.types.provider_resource_name.ProviderResourceName"
    provider_resource_id: (
        "capo_securityagent.types.provider_resource_id.ProviderResourceId"
    )
    organization: (
        "capo_securityagent.types.azure_dev_ops_organization.AzureDevOpsOrganization"
    )
    """<p>The name of the Azure DevOps organization that owns the repository.</p>"""
    project: NotRequired["str"]
    """<p>The name of the Azure DevOps project that contains the repository.</p>"""
    project_id: NotRequired["str"]
    """<p>The GUID of the Azure DevOps project that contains the repository.</p>"""
    access_type: NotRequired["capo_securityagent.types.access_type.AccessType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AzureDevOpsRepositoryMetadata:
    out: AzureDevOpsRepositoryMetadata = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("providerResourceId") is not None:
        out["provider_resource_id"] = data["providerResourceId"]
    else:
        out["provider_resource_id"] = ""
    if data.get("organization") is not None:
        out["organization"] = data["organization"]
    else:
        out["organization"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    if data.get("projectId") is not None:
        out["project_id"] = data["projectId"]
    if data.get("accessType") is not None:
        import capo_securityagent.types.access_type

        out["access_type"] = capo_securityagent.types.access_type._deserialize_json(
            data["accessType"]
        )
    return out
