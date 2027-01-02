"""Generated from Smithy shape ``com.amazonaws.amplify#CreateDomainAssociationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amplify.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amplify.types.domain_association


class CreateDomainAssociationResult(TypedDict, closed=True):
    domain_association: "capo_amplify.types.domain_association.DomainAssociation"
    """<p> Describes the structure of a domain association, which associates a custom domain with an Amplify app. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDomainAssociationResult:
    out: CreateDomainAssociationResult = {}  # type: ignore[typeddict-item]
    if data.get("domainAssociation") is not None:
        import capo_amplify.types.domain_association

        out["domain_association"] = (
            capo_amplify.types.domain_association._deserialize_json(
                data["domainAssociation"]
            )
        )
    else:
        raise DeserializationError(
            "CreateDomainAssociationResult.domain_association required"
        )
    return out
