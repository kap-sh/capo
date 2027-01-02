"""Generated from Smithy shape ``com.amazonaws.iot#ListCACertificatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.ca_certificates
    import capo_iot.types.marker


class ListCACertificatesResponse(TypedDict, closed=True):
    certificates: NotRequired["capo_iot.types.ca_certificates.CACertificates"]
    """<p>The CA certificates registered in your Amazon Web Services account.</p>"""
    next_marker: NotRequired["capo_iot.types.marker.Marker"]
    """<p>The current position within the list of CA certificates.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCACertificatesResponse:
    out: ListCACertificatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificates") is not None:
        import capo_iot.types.ca_certificates

        out["certificates"] = capo_iot.types.ca_certificates._deserialize_json(
            data["certificates"]
        )
    if data.get("nextMarker") is not None:
        out["next_marker"] = data["nextMarker"]
    return out
