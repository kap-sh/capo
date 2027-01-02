"""Generated from Smithy shape ``com.amazonaws.sesv2#PutAccountVdmAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.vdm_attributes


class PutAccountVdmAttributesRequest(TypedDict, closed=True):
    vdm_attributes: "capo_sesv2.types.vdm_attributes.VdmAttributes"
    """<p>The VDM attributes that you wish to apply to your Amazon SES account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutAccountVdmAttributesRequest) -> dict:
    out: dict = {}
    import capo_sesv2.types.vdm_attributes

    out["VdmAttributes"] = capo_sesv2.types.vdm_attributes._serialize_json(
        value["vdm_attributes"]
    )
    return out
