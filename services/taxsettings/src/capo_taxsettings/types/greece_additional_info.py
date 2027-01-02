"""Generated from Smithy shape ``com.amazonaws.taxsettings#GreeceAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.contracting_authority_code


class GreeceAdditionalInfo(TypedDict, closed=True):
    contracting_authority_code: NotRequired[
        "capo_taxsettings.types.contracting_authority_code.ContractingAuthorityCode"
    ]
    """<p>The code of contracting authority for e-invoicing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GreeceAdditionalInfo) -> dict:
    out: dict = {}
    if "contracting_authority_code" in value:
        out["contractingAuthorityCode"] = value["contracting_authority_code"]
    return out


def _deserialize_json(data: dict) -> GreeceAdditionalInfo:
    out: GreeceAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("contractingAuthorityCode") is not None:
        out["contracting_authority_code"] = data["contractingAuthorityCode"]
    return out
