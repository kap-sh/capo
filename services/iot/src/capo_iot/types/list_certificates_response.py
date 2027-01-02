"""Generated from Smithy shape ``com.amazonaws.iot#ListCertificatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificates
    import capo_iot.types.marker


class ListCertificatesResponse(TypedDict, closed=True):
    certificates: NotRequired["capo_iot.types.certificates.Certificates"]
    """<p>The descriptions of the certificates.</p>"""
    next_marker: NotRequired["capo_iot.types.marker.Marker"]
    """<p>The marker for the next set of results, or null if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCertificatesResponse:
    out: ListCertificatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificates") is not None:
        import capo_iot.types.certificates

        out["certificates"] = capo_iot.types.certificates._deserialize_json(
            data["certificates"]
        )
    if data.get("nextMarker") is not None:
        out["next_marker"] = data["nextMarker"]
    return out
