"""Generated from Smithy shape ``com.amazonaws.groundstation#EphemerisItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_groundstation.types.ephemeris_priority
    import capo_groundstation.types.ephemeris_status
    import capo_groundstation.types.ephemeris_type
    import capo_groundstation.types.s3_object
    import capo_groundstation.types.safe_name
    import capo_groundstation.types.uuid


class EphemerisItem(TypedDict, closed=True):
    ephemeris_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>The AWS Ground Station ephemeris ID.</p>"""
    ephemeris_type: NotRequired["capo_groundstation.types.ephemeris_type.EphemerisType"]
    """<p>The type of ephemeris.</p>"""
    status: NotRequired["capo_groundstation.types.ephemeris_status.EphemerisStatus"]
    """<p>The status of the ephemeris.</p>"""
    priority: NotRequired[
        "capo_groundstation.types.ephemeris_priority.EphemerisPriority"
    ]
    """<p>A priority score that determines which ephemeris to use when multiple ephemerides overlap.</p> <p>Higher numbers take precedence. The default is 1. Must be 1 or greater.</p>"""
    enabled: NotRequired["bool"]
    """<p>Whether or not the ephemeris is enabled.</p>"""
    creation_time: NotRequired["datetime.datetime"]
    """<p>The time the ephemeris was uploaded in UTC.</p>"""
    name: NotRequired["capo_groundstation.types.safe_name.SafeName"]
    """<p>A name that you can use to identify the ephemeris.</p>"""
    source_s3_object: NotRequired["capo_groundstation.types.s3_object.S3Object"]
    """<p>Source Amazon S3 object used for the ephemeris.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EphemerisItem:
    out: EphemerisItem = {}  # type: ignore[typeddict-item]
    if data.get("ephemerisId") is not None:
        out["ephemeris_id"] = data["ephemerisId"]
    if data.get("ephemerisType") is not None:
        import capo_groundstation.types.ephemeris_type

        out["ephemeris_type"] = (
            capo_groundstation.types.ephemeris_type._deserialize_json(
                data["ephemerisType"]
            )
        )
    if data.get("status") is not None:
        import capo_groundstation.types.ephemeris_status

        out["status"] = capo_groundstation.types.ephemeris_status._deserialize_json(
            data["status"]
        )
    if data.get("priority") is not None:
        out["priority"] = data["priority"]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    if data.get("creationTime") is not None:
        import capo_groundstation.types._prelude.timestamp

        out["creation_time"] = (
            capo_groundstation.types._prelude.timestamp._deserialize_json(
                data["creationTime"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("sourceS3Object") is not None:
        import capo_groundstation.types.s3_object

        out["source_s3_object"] = capo_groundstation.types.s3_object._deserialize_json(
            data["sourceS3Object"]
        )
    return out
