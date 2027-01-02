"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListDomainAssociationsForAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.domain_association_summary_list
    import capo_amplifygen3.types.next_token


class ListDomainAssociationsForAppResponse(TypedDict, closed=True):
    domain_associations: "capo_amplifygen3.types.domain_association_summary_list.DomainAssociationSummaryList"
    """<p>The domain associations.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDomainAssociationsForAppResponse:
    out: ListDomainAssociationsForAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainAssociations") is not None:
        import capo_amplifygen3.types.domain_association_summary_list

        out["domain_associations"] = (
            capo_amplifygen3.types.domain_association_summary_list._deserialize_json(
                data["DomainAssociations"]
            )
        )
    else:
        out["domain_associations"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
