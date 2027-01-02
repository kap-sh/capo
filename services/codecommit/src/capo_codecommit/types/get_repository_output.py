"""Generated from Smithy shape ``com.amazonaws.codecommit#GetRepositoryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.repository_metadata


class GetRepositoryOutput(TypedDict, closed=True):
    repository_metadata: NotRequired[
        "capo_codecommit.types.repository_metadata.RepositoryMetadata"
    ]
    """<p>Information about the repository.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRepositoryOutput:
    out: GetRepositoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("repositoryMetadata") is not None:
        import capo_codecommit.types.repository_metadata

        out["repository_metadata"] = (
            capo_codecommit.types.repository_metadata._deserialize_aws_json_1_1(
                data["repositoryMetadata"]
            )
        )
    return out
