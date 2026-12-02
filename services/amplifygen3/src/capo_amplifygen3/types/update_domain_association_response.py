"""Generated from Smithy shape ``com.amazonaws.amplifygen3#UpdateDomainAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.domain_association_status


class UpdateDomainAssociationResponse(TypedDict, closed=True):
    domain_status: (
        "capo_amplifygen3.types.domain_association_status.DomainAssociationStatus"
    )
    """<p>The status of the domain association.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateDomainAssociationResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.domain_association_status

    out["DomainStatus"] = (
        capo_amplifygen3.types.domain_association_status.serialize_json(
            value["domain_status"]
        )
    )
    return out


def deserialize_json(data: dict) -> UpdateDomainAssociationResponse:
    out: UpdateDomainAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainStatus") is not None:
        import capo_amplifygen3.types.domain_association_status

        out["domain_status"] = (
            capo_amplifygen3.types.domain_association_status.deserialize_json(
                data["DomainStatus"]
            )
        )
    else:
        import typing

        out["domain_status"] = typing.cast(
            "capo_amplifygen3.types.domain_association_status.DomainAssociationStatus",
            "",
        )
    return out
