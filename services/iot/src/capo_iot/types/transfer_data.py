"""Generated from Smithy shape ``com.amazonaws.iot#TransferData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.date_type
    import capo_iot.types.message


class TransferData(TypedDict, closed=True):
    transfer_message: NotRequired["capo_iot.types.message.Message"]
    """<p>The transfer message.</p>"""
    reject_reason: NotRequired["capo_iot.types.message.Message"]
    """<p>The reason why the transfer was rejected.</p>"""
    transfer_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date the transfer took place.</p>"""
    accept_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date the transfer was accepted.</p>"""
    reject_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date the transfer was rejected.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TransferData:
    out: TransferData = {}  # type: ignore[typeddict-item]
    if data.get("transferMessage") is not None:
        out["transfer_message"] = data["transferMessage"]
    if data.get("rejectReason") is not None:
        out["reject_reason"] = data["rejectReason"]
    if data.get("transferDate") is not None:
        import capo_iot.types.date_type

        out["transfer_date"] = capo_iot.types.date_type._deserialize_json(
            data["transferDate"]
        )
    if data.get("acceptDate") is not None:
        import capo_iot.types.date_type

        out["accept_date"] = capo_iot.types.date_type._deserialize_json(
            data["acceptDate"]
        )
    if data.get("rejectDate") is not None:
        import capo_iot.types.date_type

        out["reject_date"] = capo_iot.types.date_type._deserialize_json(
            data["rejectDate"]
        )
    return out
