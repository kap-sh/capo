"""Generated from Smithy shape ``com.amazonaws.taxsettings#TaxExemptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_taxsettings.types.tax_exemption

TaxExemptions: TypeAlias = list["capo_taxsettings.types.tax_exemption.TaxExemption"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaxExemptions:
    import capo_taxsettings.types.tax_exemption

    out: TaxExemptions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_taxsettings.types.tax_exemption._deserialize_json(item))
    return out
