"""Generated from Smithy shape ``com.amazonaws.taxsettings#TaxExemptionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.generic_string
    import capo_taxsettings.types.tax_exemptions


class TaxExemptionDetails(TypedDict, closed=True):
    tax_exemptions: NotRequired["capo_taxsettings.types.tax_exemptions.TaxExemptions"]
    """<p>Tax exemptions. </p>"""
    heritage_obtained_details: NotRequired["bool"]
    """<p>The indicator if the tax exemption is inherited from the consolidated billing family management account. </p>"""
    heritage_obtained_parent_entity: NotRequired[
        "capo_taxsettings.types.generic_string.GenericString"
    ]
    """<p>The consolidated billing family management account the tax exemption inherited from. </p>"""
    heritage_obtained_reason: NotRequired[
        "capo_taxsettings.types.generic_string.GenericString"
    ]
    """<p>The reason of the heritage inheritance. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaxExemptionDetails:
    out: TaxExemptionDetails = {}  # type: ignore[typeddict-item]
    if data.get("taxExemptions") is not None:
        import capo_taxsettings.types.tax_exemptions

        out["tax_exemptions"] = capo_taxsettings.types.tax_exemptions._deserialize_json(
            data["taxExemptions"]
        )
    if data.get("heritageObtainedDetails") is not None:
        out["heritage_obtained_details"] = data["heritageObtainedDetails"]
    if data.get("heritageObtainedParentEntity") is not None:
        out["heritage_obtained_parent_entity"] = data["heritageObtainedParentEntity"]
    if data.get("heritageObtainedReason") is not None:
        out["heritage_obtained_reason"] = data["heritageObtainedReason"]
    return out
