"""Generated from Smithy shape ``com.amazonaws.iot#CertificateValidity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.date_type


class CertificateValidity(TypedDict, closed=True):
    not_before: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The certificate is not valid before this date.</p>"""
    not_after: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The certificate is not valid after this date.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CertificateValidity:
    out: CertificateValidity = {}  # type: ignore[typeddict-item]
    if data.get("notBefore") is not None:
        import capo_iot.types.date_type

        out["not_before"] = capo_iot.types.date_type._deserialize_json(
            data["notBefore"]
        )
    if data.get("notAfter") is not None:
        import capo_iot.types.date_type

        out["not_after"] = capo_iot.types.date_type._deserialize_json(data["notAfter"])
    return out
