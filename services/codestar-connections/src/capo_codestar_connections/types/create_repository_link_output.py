"""Generated from Smithy shape ``com.amazonaws.codestarconnections#CreateRepositoryLinkOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codestar_connections.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codestar_connections.types.repository_link_info


class CreateRepositoryLinkOutput(TypedDict, closed=True):
    repository_link_info: (
        "capo_codestar_connections.types.repository_link_info.RepositoryLinkInfo"
    )
    """<p>The returned information about the created repository link.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateRepositoryLinkOutput:
    out: CreateRepositoryLinkOutput = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryLinkInfo") is not None:
        import capo_codestar_connections.types.repository_link_info

        out["repository_link_info"] = (
            capo_codestar_connections.types.repository_link_info._deserialize_aws_json_1_0(
                data["RepositoryLinkInfo"]
            )
        )
    else:
        raise DeserializationError(
            "CreateRepositoryLinkOutput.repository_link_info required"
        )
    return out
