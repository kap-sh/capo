"""Generated from Smithy shape ``com.amazonaws.codeartifact#CreateDomainResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.domain_description


class CreateDomainResult(TypedDict, closed=True):
    domain: NotRequired["capo_codeartifact.types.domain_description.DomainDescription"]
    """<p> Contains information about the created domain after processing the request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDomainResult:
    out: CreateDomainResult = {}  # type: ignore[typeddict-item]
    if data.get("domain") is not None:
        import capo_codeartifact.types.domain_description

        out["domain"] = capo_codeartifact.types.domain_description._deserialize_json(
            data["domain"]
        )
    return out
