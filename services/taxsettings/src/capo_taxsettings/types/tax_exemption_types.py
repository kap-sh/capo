"""Generated from Smithy shape ``com.amazonaws.taxsettings#TaxExemptionTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_taxsettings.types.tax_exemption_type

TaxExemptionTypes: TypeAlias = list[
    "capo_taxsettings.types.tax_exemption_type.TaxExemptionType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaxExemptionTypes:
    import capo_taxsettings.types.tax_exemption_type

    out: TaxExemptionTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_taxsettings.types.tax_exemption_type._deserialize_json(item))
    return out
