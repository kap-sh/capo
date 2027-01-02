"""Generated from Smithy shape ``com.amazonaws.codeartifact#DisassociateExternalConnectionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.repository_description


class DisassociateExternalConnectionResult(TypedDict, closed=True):
    repository: NotRequired[
        "capo_codeartifact.types.repository_description.RepositoryDescription"
    ]
    """<p> The repository associated with the removed external connection. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateExternalConnectionResult:
    out: DisassociateExternalConnectionResult = {}  # type: ignore[typeddict-item]
    if data.get("repository") is not None:
        import capo_codeartifact.types.repository_description

        out["repository"] = (
            capo_codeartifact.types.repository_description._deserialize_json(
                data["repository"]
            )
        )
    return out
