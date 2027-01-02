"""Generated from Smithy shape ``com.amazonaws.opensearch#ListDomainNamesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_info_list


class ListDomainNamesResponse(TypedDict, closed=True):
    domain_names: NotRequired["capo_opensearch.types.domain_info_list.DomainInfoList"]
    """<p>The names of all OpenSearch Service domains owned by the current user and their respective engine types.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDomainNamesResponse:
    out: ListDomainNamesResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainNames") is not None:
        import capo_opensearch.types.domain_info_list

        out["domain_names"] = capo_opensearch.types.domain_info_list._deserialize_json(
            data["DomainNames"]
        )
    return out
