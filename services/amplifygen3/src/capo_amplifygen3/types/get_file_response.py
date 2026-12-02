"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetFileResponse``."""

from typing_extensions import TypedDict


class GetFileResponse(TypedDict, closed=True):
    file_path: "str"
    """<p>The path of the file that was returned.</p>"""
    content: "bytes"
    """<p>The contents of the file.</p>"""
    sha: "str"
    """<p>The Git object ID (blob SHA) of the file's contents. It changes whenever the file's contents change.</p>"""
    size: "int"
    """<p>The size of the file, in bytes.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetFileResponse) -> dict:
    out: dict = {}
    out["FilePath"] = value["file_path"]
    import capo_amplifygen3.types._prelude.blob

    out["Content"] = capo_amplifygen3.types._prelude.blob.serialize_json(
        value["content"]
    )
    out["Sha"] = value["sha"]
    out["Size"] = value["size"]
    return out


def deserialize_json(data: dict) -> GetFileResponse:
    out: GetFileResponse = {}  # type: ignore[typeddict-item]
    if data.get("FilePath") is not None:
        out["file_path"] = data["FilePath"]
    else:
        out["file_path"] = ""
    if data.get("Content") is not None:
        import capo_amplifygen3.types._prelude.blob

        out["content"] = capo_amplifygen3.types._prelude.blob.deserialize_json(
            data["Content"]
        )
    else:
        out["content"] = b""
    if data.get("Sha") is not None:
        out["sha"] = data["Sha"]
    else:
        out["sha"] = ""
    if data.get("Size") is not None:
        out["size"] = data["Size"]
    else:
        out["size"] = 0
    return out
