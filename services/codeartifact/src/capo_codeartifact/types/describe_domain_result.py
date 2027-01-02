"""Generated from Smithy shape ``com.amazonaws.codeartifact#DescribeDomainResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.domain_description


class DescribeDomainResult(TypedDict, closed=True):
    domain: NotRequired["capo_codeartifact.types.domain_description.DomainDescription"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDomainResult:
    out: DescribeDomainResult = {}  # type: ignore[typeddict-item]
    if data.get("domain") is not None:
        import capo_codeartifact.types.domain_description

        out["domain"] = capo_codeartifact.types.domain_description._deserialize_json(
            data["domain"]
        )
    return out
