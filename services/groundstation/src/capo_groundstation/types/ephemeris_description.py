"""Generated from Smithy shape ``com.amazonaws.groundstation#EphemerisDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.s3_object
    import capo_groundstation.types.unbounded_string


class EphemerisDescription(TypedDict, closed=True):
    source_s3_object: NotRequired["capo_groundstation.types.s3_object.S3Object"]
    """<p>Source Amazon S3 object used for the ephemeris.</p>"""
    ephemeris_data: NotRequired[
        "capo_groundstation.types.unbounded_string.UnboundedString"
    ]
    """<p>Supplied ephemeris data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EphemerisDescription:
    out: EphemerisDescription = {}  # type: ignore[typeddict-item]
    if data.get("sourceS3Object") is not None:
        import capo_groundstation.types.s3_object

        out["source_s3_object"] = capo_groundstation.types.s3_object._deserialize_json(
            data["sourceS3Object"]
        )
    if data.get("ephemerisData") is not None:
        out["ephemeris_data"] = data["ephemerisData"]
    return out
