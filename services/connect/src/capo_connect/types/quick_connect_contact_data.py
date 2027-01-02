"""Generated from Smithy shape ``com.amazonaws.connect#QuickConnectContactData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_id
    import capo_connect.types.quick_connect_id
    import capo_connect.types.quick_connect_name
    import capo_connect.types.quick_connect_type
    import capo_connect.types.timestamp


class QuickConnectContactData(TypedDict, closed=True):
    contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p> The contact ID for quick connect contact data. </p>"""
    initiation_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p> Timestamp when the quick connect contact was initiated. </p>"""
    quick_connect_id: NotRequired["capo_connect.types.quick_connect_id.QuickConnectId"]
    """<p> The quick connect ID. </p>"""
    quick_connect_name: NotRequired[
        "capo_connect.types.quick_connect_name.QuickConnectName"
    ]
    """<p> The name of the quick connect. </p>"""
    quick_connect_type: NotRequired[
        "capo_connect.types.quick_connect_type.QuickConnectType"
    ]
    """<p> The type of the quick connect. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QuickConnectContactData:
    out: QuickConnectContactData = {}  # type: ignore[typeddict-item]
    if data.get("ContactId") is not None:
        out["contact_id"] = data["ContactId"]
    if data.get("InitiationTimestamp") is not None:
        import capo_connect.types.timestamp

        out["initiation_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["InitiationTimestamp"]
        )
    if data.get("QuickConnectId") is not None:
        out["quick_connect_id"] = data["QuickConnectId"]
    if data.get("QuickConnectName") is not None:
        out["quick_connect_name"] = data["QuickConnectName"]
    if data.get("QuickConnectType") is not None:
        import capo_connect.types.quick_connect_type

        out["quick_connect_type"] = (
            capo_connect.types.quick_connect_type._deserialize_json(
                data["QuickConnectType"]
            )
        )
    return out
