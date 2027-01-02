"""Generated from Smithy shape ``com.amazonaws.amplify#ListDomainAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.domain_associations
    import capo_amplify.types.next_token


class ListDomainAssociationsResult(TypedDict, closed=True):
    domain_associations: "capo_amplify.types.domain_associations.DomainAssociations"
    """<p> A list of domain associations. </p>"""
    next_token: NotRequired["capo_amplify.types.next_token.NextToken"]
    """<p> A pagination token. If non-null, a pagination token is returned in a result. Pass its value in another request to retrieve more entries. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDomainAssociationsResult:
    out: ListDomainAssociationsResult = {}  # type: ignore[typeddict-item]
    if data.get("domainAssociations") is not None:
        import capo_amplify.types.domain_associations

        out["domain_associations"] = (
            capo_amplify.types.domain_associations._deserialize_json(
                data["domainAssociations"]
            )
        )
    else:
        out["domain_associations"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
