"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchGetArtifactMetadataInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.agent_space_id
    import capo_securityagent.types.artifact_ids


class BatchGetArtifactMetadataInput(TypedDict, closed=True):
    agent_space_id: "capo_securityagent.types.agent_space_id.AgentSpaceId"
    """<p>The unique identifier of the agent space that contains the artifacts.</p>"""
    artifact_ids: "capo_securityagent.types.artifact_ids.ArtifactIds"
    """<p>The list of artifact identifiers to retrieve metadata for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetArtifactMetadataInput) -> dict:
    out: dict = {}
    out["agentSpaceId"] = value["agent_space_id"]
    import capo_securityagent.types.artifact_ids

    out["artifactIds"] = capo_securityagent.types.artifact_ids._serialize_json(
        value["artifact_ids"]
    )
    return out
