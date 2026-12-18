"""Generated from Smithy shape ``com.amazonaws.omics#GetAnnotationStoreVersionRequest``."""

from typing_extensions import TypedDict


class GetAnnotationStoreVersionRequest(TypedDict, closed=True):
    name: "str"
    """<p> The name given to an annotation store version to distinguish it from others. </p>"""
    version_name: "str"
    """<p> The name given to an annotation store version to distinguish it from others. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAnnotationStoreVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAnnotationStoreVersionRequest:
    out: GetAnnotationStoreVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("versionName") is not None:
        out["version_name"] = data["versionName"]
    else:
        out["version_name"] = ""
    return out
