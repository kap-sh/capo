"""Generated from Smithy shape ``com.amazonaws.taxsettings#PutTaxExemptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.generic_string


class PutTaxExemptionResponse(TypedDict, closed=True):
    case_id: NotRequired["capo_taxsettings.types.generic_string.GenericString"]
    """<p>The customer support case ID. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutTaxExemptionResponse:
    out: PutTaxExemptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("caseId") is not None:
        out["case_id"] = data["caseId"]
    return out
