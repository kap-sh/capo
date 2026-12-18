"""Generated from Smithy shape ``com.amazonaws.neptunedata#CancelLoaderJobInput``."""

from typing_extensions import TypedDict


class CancelLoaderJobInput(TypedDict, closed=True):
    load_id: "str"
    """<p>The ID of the load job to be deleted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelLoaderJobInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelLoaderJobInput:
    out: CancelLoaderJobInput = {}  # type: ignore[typeddict-item]
    if data.get("loadId") is not None:
        out["load_id"] = data["loadId"]
    else:
        out["load_id"] = ""
    return out
