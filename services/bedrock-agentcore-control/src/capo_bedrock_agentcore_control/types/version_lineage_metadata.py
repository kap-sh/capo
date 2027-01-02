"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#VersionLineageMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.branch_name
    import capo_bedrock_agentcore_control.types.configuration_bundle_version_list
    import capo_bedrock_agentcore_control.types.version_created_by_source


class VersionLineageMetadata(TypedDict, closed=True):
    parent_version_ids: NotRequired[
        "capo_bedrock_agentcore_control.types.configuration_bundle_version_list.ConfigurationBundleVersionList"
    ]
    """<p>A list of parent version identifiers. Regular commits have 0-1 parents. Merge commits have 2 parents: the target branch parent and the source branch parent. The first parent represents the primary lineage.</p>"""
    branch_name: NotRequired[
        "capo_bedrock_agentcore_control.types.branch_name.BranchName"
    ]
    """<p>The branch name for this version. If not specified, inherits the parent's branch or defaults to <code>mainline</code>.</p>"""
    created_by: NotRequired[
        "capo_bedrock_agentcore_control.types.version_created_by_source.VersionCreatedBySource"
    ]
    """<p>The source that created this version.</p>"""
    commit_message: NotRequired["str"]
    """<p>A commit message describing the changes in this version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VersionLineageMetadata:
    out: VersionLineageMetadata = {}  # type: ignore[typeddict-item]
    if data.get("parentVersionIds") is not None:
        import capo_bedrock_agentcore_control.types.configuration_bundle_version_list

        out["parent_version_ids"] = (
            capo_bedrock_agentcore_control.types.configuration_bundle_version_list._deserialize_json(
                data["parentVersionIds"]
            )
        )
    if data.get("branchName") is not None:
        out["branch_name"] = data["branchName"]
    if data.get("createdBy") is not None:
        import capo_bedrock_agentcore_control.types.version_created_by_source

        out["created_by"] = (
            capo_bedrock_agentcore_control.types.version_created_by_source._deserialize_json(
                data["createdBy"]
            )
        )
    if data.get("commitMessage") is not None:
        out["commit_message"] = data["commitMessage"]
    return out
