"""Generated from Smithy shape ``com.amazonaws.taxsettings#NewZealandAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.new_zealand_peppol_id


class NewZealandAdditionalInfo(TypedDict, closed=True):
    peppol_id: NotRequired[
        "capo_taxsettings.types.new_zealand_peppol_id.NewZealandPeppolId"
    ]
    """<p>The Peppol ID used for electronic invoicing (e-invoicing) in New Zealand. Must be your 13-digit New Zealand Business Number (NZBN), without the <code>0088</code> scheme prefix. Only accepted when the <code>sector</code> is <code>Government</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NewZealandAdditionalInfo) -> dict:
    out: dict = {}
    if "peppol_id" in value:
        out["peppolId"] = value["peppol_id"]
    return out


def _deserialize_json(data: dict) -> NewZealandAdditionalInfo:
    out: NewZealandAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("peppolId") is not None:
        out["peppol_id"] = data["peppolId"]
    return out
