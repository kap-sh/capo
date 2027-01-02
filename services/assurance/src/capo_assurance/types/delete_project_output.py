"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteProjectOutput``."""

from typing_extensions import NotRequired, TypedDict


class DeleteProjectOutput(TypedDict, closed=True):
    message: NotRequired["str"]
    """<p>A human-readable confirmation message describing the deletion result.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteProjectOutput:
    out: DeleteProjectOutput = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
