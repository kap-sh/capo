"""Generated from Smithy shape ``com.amazonaws.codeconnections#GetRepositorySyncStatusInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codeconnections.types.branch_name
    import capo_codeconnections.types.repository_link_id
    import capo_codeconnections.types.sync_configuration_type


class GetRepositorySyncStatusInput(TypedDict, closed=True):
    branch: "capo_codeconnections.types.branch_name.BranchName"
    """<p>The branch of the repository link for the requested repository sync status.</p>"""
    repository_link_id: "capo_codeconnections.types.repository_link_id.RepositoryLinkId"
    """<p>The repository link ID for the requested repository sync status.</p>"""
    sync_type: (
        "capo_codeconnections.types.sync_configuration_type.SyncConfigurationType"
    )
    """<p>The sync type of the requested sync status.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetRepositorySyncStatusInput) -> dict:
    out: dict = {}
    out["Branch"] = value["branch"]
    out["RepositoryLinkId"] = value["repository_link_id"]
    import capo_codeconnections.types.sync_configuration_type

    out["SyncType"] = (
        capo_codeconnections.types.sync_configuration_type._serialize_aws_json_1_0(
            value["sync_type"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetRepositorySyncStatusInput) -> dict:
    out: dict = {}
    out["Branch"] = value["branch"]
    out["RepositoryLinkId"] = value["repository_link_id"]
    import capo_codeconnections.types.sync_configuration_type

    out["SyncType"] = (
        capo_codeconnections.types.sync_configuration_type._serialize_cbor(
            value["sync_type"]
        )
    )
    return out
