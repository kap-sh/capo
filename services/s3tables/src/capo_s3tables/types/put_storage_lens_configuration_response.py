"""Generated from Smithy shape ``com.amazonaws.s3tables#PutStorageLensConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.storage_lens_arn


class PutStorageLensConfigurationResponse(TypedDict, closed=True):
    arn: "capo_s3tables.types.storage_lens_arn.StorageLensARN"
    """<p>The Amazon Resource Name (ARN) of the S3 Storage Lens configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutStorageLensConfigurationResponse) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out


def deserialize_json(data: dict) -> PutStorageLensConfigurationResponse:
    out: PutStorageLensConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out
