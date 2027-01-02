"""Generated from Smithy shape ``com.amazonaws.amplify#FileUploadUrls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.file_name
    import capo_amplify.types.upload_url

FileUploadUrls: TypeAlias = dict[
    "capo_amplify.types.file_name.FileName", "capo_amplify.types.upload_url.UploadUrl"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FileUploadUrls:
    out: FileUploadUrls = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
