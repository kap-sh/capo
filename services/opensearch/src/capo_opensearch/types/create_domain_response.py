"""Generated from Smithy shape ``com.amazonaws.opensearch#CreateDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_status


class CreateDomainResponse(TypedDict, closed=True):
    domain_status: NotRequired["capo_opensearch.types.domain_status.DomainStatus"]
    """<p>The status of the newly created domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDomainResponse:
    out: CreateDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainStatus") is not None:
        import capo_opensearch.types.domain_status

        out["domain_status"] = capo_opensearch.types.domain_status._deserialize_json(
            data["DomainStatus"]
        )
    return out
