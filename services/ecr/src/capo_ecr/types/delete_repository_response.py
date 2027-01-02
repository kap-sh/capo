"""Generated from Smithy shape ``com.amazonaws.ecr#DeleteRepositoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.repository


class DeleteRepositoryResponse(TypedDict, closed=True):
    repository: NotRequired["capo_ecr.types.repository.Repository"]
    """<p>The repository that was deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteRepositoryResponse:
    out: DeleteRepositoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("repository") is not None:
        import capo_ecr.types.repository

        out["repository"] = capo_ecr.types.repository._deserialize_aws_json_1_1(
            data["repository"]
        )
    return out
