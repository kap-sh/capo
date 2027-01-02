"""Generated from Smithy shape ``com.amazonaws.cloudsearch#ListDomainNamesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudsearch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudsearch.types.domain_name_map


class ListDomainNamesResponse(TypedDict, closed=True):
    domain_names: NotRequired["capo_cloudsearch.types.domain_name_map.DomainNameMap"]
    """<p>The names of the search domains owned by an account.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListDomainNamesResponse:
    out: ListDomainNamesResponse = {}  # type: ignore[typeddict-item]
    child_domain_names = el.find("DomainNames")
    if child_domain_names is not None:
        import capo_cloudsearch.types.domain_name_map

        out["domain_names"] = capo_cloudsearch.types.domain_name_map._deserialize_query(
            child_domain_names
        )
    return out
