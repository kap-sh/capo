"""Generated from Smithy shape ``com.amazonaws.neptunedata#CancelOpenCypherQueryOutput``."""

from typing_extensions import NotRequired, TypedDict


class CancelOpenCypherQueryOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>The cancellation status of the openCypher query.</p>"""
    payload: NotRequired["bool"]
    """<p>The cancelation payload for the openCypher query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelOpenCypherQueryOutput:
    out: CancelOpenCypherQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("payload") is not None:
        out["payload"] = data["payload"]
    return out
