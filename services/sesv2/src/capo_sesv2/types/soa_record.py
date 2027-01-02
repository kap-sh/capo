"""Generated from Smithy shape ``com.amazonaws.sesv2#SOARecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.admin_email
    import capo_sesv2.types.primary_name_server
    import capo_sesv2.types.serial_number


class SOARecord(TypedDict, closed=True):
    primary_name_server: NotRequired[
        "capo_sesv2.types.primary_name_server.PrimaryNameServer"
    ]
    """<p>Primary name server specified in the SOA record.</p>"""
    admin_email: NotRequired["capo_sesv2.types.admin_email.AdminEmail"]
    """<p>Administrative contact email from the SOA record.</p>"""
    serial_number: "capo_sesv2.types.serial_number.SerialNumber"
    """<p>Serial number from the SOA record.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SOARecord:
    out: SOARecord = {}  # type: ignore[typeddict-item]
    if data.get("PrimaryNameServer") is not None:
        out["primary_name_server"] = data["PrimaryNameServer"]
    if data.get("AdminEmail") is not None:
        out["admin_email"] = data["AdminEmail"]
    if data.get("SerialNumber") is not None:
        out["serial_number"] = data["SerialNumber"]
    else:
        out["serial_number"] = 0
    return out
