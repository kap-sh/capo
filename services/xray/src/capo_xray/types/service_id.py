"""Generated from Smithy shape ``com.amazonaws.xray#ServiceId``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.service_names
    import capo_xray.types.string


class ServiceId(TypedDict, closed=True):
    name: NotRequired["capo_xray.types.string.String"]
    """<p></p>"""
    names: NotRequired["capo_xray.types.service_names.ServiceNames"]
    """<p></p>"""
    account_id: NotRequired["capo_xray.types.string.String"]
    """<p></p>"""
    type: NotRequired["capo_xray.types.string.String"]
    """<p></p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceId:
    out: ServiceId = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Names") is not None:
        import capo_xray.types.service_names

        out["names"] = capo_xray.types.service_names._deserialize_json(data["Names"])
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
