"""Generated from Smithy shape ``com.amazonaws.taxsettings#TaxExemptionType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.authorities
    import capo_taxsettings.types.display_name
    import capo_taxsettings.types.generic_string


class TaxExemptionType(TypedDict, closed=True):
    display_name: NotRequired["capo_taxsettings.types.display_name.DisplayName"]
    """<p>The tax exemption's type display name. </p>"""
    description: NotRequired["capo_taxsettings.types.generic_string.GenericString"]
    """<p>The tax exemption's type description. </p>"""
    applicable_jurisdictions: NotRequired[
        "capo_taxsettings.types.authorities.Authorities"
    ]
    """<p>The tax exemption's applicable jurisdictions. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaxExemptionType:
    out: TaxExemptionType = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("applicableJurisdictions") is not None:
        import capo_taxsettings.types.authorities

        out["applicable_jurisdictions"] = (
            capo_taxsettings.types.authorities._deserialize_json(
                data["applicableJurisdictions"]
            )
        )
    return out
