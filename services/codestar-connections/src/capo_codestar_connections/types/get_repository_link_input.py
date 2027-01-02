"""Generated from Smithy shape ``com.amazonaws.codestarconnections#GetRepositoryLinkInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codestar_connections.types.repository_link_id


class GetRepositoryLinkInput(TypedDict, closed=True):
    repository_link_id: (
        "capo_codestar_connections.types.repository_link_id.RepositoryLinkId"
    )
    """<p>The ID of the repository link to get.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetRepositoryLinkInput) -> dict:
    out: dict = {}
    out["RepositoryLinkId"] = value["repository_link_id"]
    return out
