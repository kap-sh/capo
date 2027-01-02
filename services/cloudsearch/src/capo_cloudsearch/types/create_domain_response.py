"""Generated from Smithy shape ``com.amazonaws.cloudsearch#CreateDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudsearch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudsearch.types.domain_status


class CreateDomainResponse(TypedDict, closed=True):
    domain_status: NotRequired["capo_cloudsearch.types.domain_status.DomainStatus"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateDomainResponse:
    out: CreateDomainResponse = {}  # type: ignore[typeddict-item]
    child_domain_status = el.find("DomainStatus")
    if child_domain_status is not None:
        import capo_cloudsearch.types.domain_status

        out["domain_status"] = capo_cloudsearch.types.domain_status._deserialize_query(
            child_domain_status
        )
    return out
