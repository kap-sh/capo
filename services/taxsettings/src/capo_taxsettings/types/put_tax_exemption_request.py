"""Generated from Smithy shape ``com.amazonaws.taxsettings#PutTaxExemptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.account_ids
    import capo_taxsettings.types.authority
    import capo_taxsettings.types.exemption_certificate
    import capo_taxsettings.types.generic_string


class PutTaxExemptionRequest(TypedDict, closed=True):
    account_ids: "capo_taxsettings.types.account_ids.AccountIds"
    """<p> The list of unique account identifiers. </p>"""
    authority: "capo_taxsettings.types.authority.Authority"
    exemption_type: "capo_taxsettings.types.generic_string.GenericString"
    """<p>The exemption type. Use the supported tax exemption type description. </p>"""
    exemption_certificate: (
        "capo_taxsettings.types.exemption_certificate.ExemptionCertificate"
    )


# --- restJson1 ser/de ---
def _serialize_json(value: PutTaxExemptionRequest) -> dict:
    out: dict = {}
    import capo_taxsettings.types.account_ids

    out["accountIds"] = capo_taxsettings.types.account_ids._serialize_json(
        value["account_ids"]
    )
    import capo_taxsettings.types.authority

    out["authority"] = capo_taxsettings.types.authority._serialize_json(
        value["authority"]
    )
    out["exemptionType"] = value["exemption_type"]
    import capo_taxsettings.types.exemption_certificate

    out["exemptionCertificate"] = (
        capo_taxsettings.types.exemption_certificate._serialize_json(
            value["exemption_certificate"]
        )
    )
    return out
