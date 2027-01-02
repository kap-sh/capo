"""Generated from Smithy shape ``com.amazonaws.glacier#OutputLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.s3_location


class OutputLocation(TypedDict, closed=True):
    s3: NotRequired["capo_glacier.types.s3_location.S3Location"]
    """<p>Describes an S3 location that will receive the results of the job request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OutputLocation) -> dict:
    out: dict = {}
    if "s3" in value:
        import capo_glacier.types.s3_location

        out["S3"] = capo_glacier.types.s3_location._serialize_json(value["s3"])
    return out


def _deserialize_json(data: dict) -> OutputLocation:
    out: OutputLocation = {}  # type: ignore[typeddict-item]
    if data.get("S3") is not None:
        import capo_glacier.types.s3_location

        out["s3"] = capo_glacier.types.s3_location._deserialize_json(data["S3"])
    return out
