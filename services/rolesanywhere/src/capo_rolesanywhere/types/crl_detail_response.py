"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#CrlDetailResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_rolesanywhere.errors import DeserializationError

if TYPE_CHECKING:
    import capo_rolesanywhere.types.crl_detail


class CrlDetailResponse(TypedDict, closed=True):
    crl: "capo_rolesanywhere.types.crl_detail.CrlDetail"
    """<p>The state of the certificate revocation list (CRL) after a read or write operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CrlDetailResponse:
    out: CrlDetailResponse = {}  # type: ignore[typeddict-item]
    if data.get("crl") is not None:
        import capo_rolesanywhere.types.crl_detail

        out["crl"] = capo_rolesanywhere.types.crl_detail._deserialize_json(data["crl"])
    else:
        raise DeserializationError("CrlDetailResponse.crl required")
    return out
