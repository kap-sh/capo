"""Generated from Smithy shape ``com.amazonaws.codecommit#CreateRepositoryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.repository_metadata


class CreateRepositoryOutput(TypedDict, closed=True):
    repository_metadata: NotRequired[
        "capo_codecommit.types.repository_metadata.RepositoryMetadata"
    ]
    """<p>Information about the newly created repository.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateRepositoryOutput:
    out: CreateRepositoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("repositoryMetadata") is not None:
        import capo_codecommit.types.repository_metadata

        out["repository_metadata"] = (
            capo_codecommit.types.repository_metadata._deserialize_aws_json_1_1(
                data["repositoryMetadata"]
            )
        )
    return out
