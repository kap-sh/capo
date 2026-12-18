"""Generated from Smithy shape ``com.amazonaws.omics#GetVariantStoreRequest``."""

from typing_extensions import TypedDict


class GetVariantStoreRequest(TypedDict, closed=True):
    name: "str"
    """<p>The store's name.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetVariantStoreRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetVariantStoreRequest:
    out: GetVariantStoreRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    return out
