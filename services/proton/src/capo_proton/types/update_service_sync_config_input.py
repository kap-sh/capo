"""Generated from Smithy shape ``com.amazonaws.proton#UpdateServiceSyncConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_proton.types.git_branch_name
    import capo_proton.types.ops_file_path
    import capo_proton.types.repository_name
    import capo_proton.types.repository_provider
    import capo_proton.types.resource_name


class UpdateServiceSyncConfigInput(TypedDict, closed=True):
    service_name: "capo_proton.types.resource_name.ResourceName"
    """<p>The name of the service the Proton Ops file is for.</p>"""
    repository_provider: "capo_proton.types.repository_provider.RepositoryProvider"
    """<p>The name of the repository provider where the Proton Ops file is found.</p>"""
    repository_name: "capo_proton.types.repository_name.RepositoryName"
    """<p>The name of the repository where the Proton Ops file is found.</p>"""
    branch: "capo_proton.types.git_branch_name.GitBranchName"
    """<p>The name of the code repository branch where the Proton Ops file is found.</p>"""
    file_path: "capo_proton.types.ops_file_path.OpsFilePath"
    """<p>The path to the Proton Ops file.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateServiceSyncConfigInput) -> dict:
    out: dict = {}
    out["serviceName"] = value["service_name"]
    out["repositoryProvider"] = value["repository_provider"]
    out["repositoryName"] = value["repository_name"]
    out["branch"] = value["branch"]
    out["filePath"] = value["file_path"]
    return out
