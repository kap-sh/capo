"""Generated from Smithy shape ``com.amazonaws.codeartifact#DeleteRepositoryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.repository_description


class DeleteRepositoryResult(TypedDict, closed=True):
    repository: NotRequired[
        "capo_codeartifact.types.repository_description.RepositoryDescription"
    ]
    """<p> Information about the deleted repository after processing the request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteRepositoryResult:
    out: DeleteRepositoryResult = {}  # type: ignore[typeddict-item]
    if data.get("repository") is not None:
        import capo_codeartifact.types.repository_description

        out["repository"] = (
            capo_codeartifact.types.repository_description._deserialize_json(
                data["repository"]
            )
        )
    return out
