"""Generated from Smithy shape ``com.amazonaws.databrew#S3TableOutputOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_databrew.errors import DeserializationError

if TYPE_CHECKING:
    import capo_databrew.types.s3_location


class S3TableOutputOptions(TypedDict, closed=True):
    location: "capo_databrew.types.s3_location.S3Location"
    """<p>Represents an Amazon S3 location (bucket name and object key) where DataBrew can write output from a job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3TableOutputOptions) -> dict:
    out: dict = {}
    import capo_databrew.types.s3_location

    out["Location"] = capo_databrew.types.s3_location._serialize_json(value["location"])
    return out


def _deserialize_json(data: dict) -> S3TableOutputOptions:
    out: S3TableOutputOptions = {}  # type: ignore[typeddict-item]
    if data.get("Location") is not None:
        import capo_databrew.types.s3_location

        out["location"] = capo_databrew.types.s3_location._deserialize_json(
            data["Location"]
        )
    else:
        raise DeserializationError("S3TableOutputOptions.location required")
    return out
