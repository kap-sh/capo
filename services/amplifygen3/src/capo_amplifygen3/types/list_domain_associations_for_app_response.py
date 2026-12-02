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
def serialize_json(value: ListDomainAssociationsForAppResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.domain_association_summary_list

    out["DomainAssociations"] = (
        capo_amplifygen3.types.domain_association_summary_list.serialize_json(
            value["domain_associations"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListDomainAssociationsForAppResponse:
    out: ListDomainAssociationsForAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainAssociations") is not None:
        import capo_amplifygen3.types.domain_association_summary_list

        out["domain_associations"] = (
            capo_amplifygen3.types.domain_association_summary_list.deserialize_json(
                data["DomainAssociations"]
            )
        )
    else:
        out["domain_associations"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
