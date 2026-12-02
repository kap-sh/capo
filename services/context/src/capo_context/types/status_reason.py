"""Generated from Smithy shape ``com.amazonaws.context#StatusReason``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.status_reason_code
    import capo_context.types.status_reason_message


class StatusReason(TypedDict, closed=True):
    code: "capo_context.types.status_reason_code.StatusReasonCode"
    """<p>Why the change happened. AWS Context currently sets <code>CONNECTION_REMOVED</code>. Handle a value you don't recognize.</p>"""
    message: "capo_context.types.status_reason_message.StatusReasonMessage"
    """<p>A human-readable description. Don't parse it.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StatusReason) -> dict:
    out: dict = {}
    import capo_context.types.status_reason_code

    out["code"] = capo_context.types.status_reason_code.serialize_cbor(value["code"])
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> StatusReason:
    out: StatusReason = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_context.types.status_reason_code

        out["code"] = capo_context.types.status_reason_code.deserialize_cbor(
            data["code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_context.types.status_reason_code.StatusReasonCode", ""
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
