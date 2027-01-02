"""Generated from Smithy shape ``com.amazonaws.groundstation#DescribeEphemerisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_groundstation.types.ephemeris_error_reason_list
    import capo_groundstation.types.ephemeris_invalid_reason
    import capo_groundstation.types.ephemeris_priority
    import capo_groundstation.types.ephemeris_status
    import capo_groundstation.types.ephemeris_type_description
    import capo_groundstation.types.safe_name
    import capo_groundstation.types.tags_map
    import capo_groundstation.types.uuid


class DescribeEphemerisResponse(TypedDict, closed=True):
    ephemeris_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>The AWS Ground Station ephemeris ID.</p>"""
    satellite_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>The AWS Ground Station satellite ID associated with ephemeris.</p>"""
    status: NotRequired["capo_groundstation.types.ephemeris_status.EphemerisStatus"]
    """<p>The status of the ephemeris.</p>"""
    priority: NotRequired[
        "capo_groundstation.types.ephemeris_priority.EphemerisPriority"
    ]
    """<p>A priority score that determines which ephemeris to use when multiple ephemerides overlap.</p> <p>Higher numbers take precedence. The default is 1. Must be 1 or greater.</p>"""
    creation_time: NotRequired["datetime.datetime"]
    """<p>The time the ephemeris was uploaded in UTC.</p>"""
    enabled: NotRequired["bool"]
    """<p>Whether or not the ephemeris is enabled.</p>"""
    name: NotRequired["capo_groundstation.types.safe_name.SafeName"]
    """<p>A name that you can use to identify the ephemeris.</p>"""
    tags: NotRequired["capo_groundstation.types.tags_map.TagsMap"]
    """<p>Tags assigned to an ephemeris.</p>"""
    supplied_data: NotRequired[
        "capo_groundstation.types.ephemeris_type_description.EphemerisTypeDescription"
    ]
    """<p>Supplied ephemeris data.</p>"""
    invalid_reason: NotRequired[
        "capo_groundstation.types.ephemeris_invalid_reason.EphemerisInvalidReason"
    ]
    """<p>Reason that an ephemeris failed validation. Appears only when the status is <code>INVALID</code>.</p>"""
    error_reasons: NotRequired[
        "capo_groundstation.types.ephemeris_error_reason_list.EphemerisErrorReasonList"
    ]
    """<p>Detailed error information for ephemerides with <code>INVALID</code> status.</p> <p>Provides specific error codes and messages to help diagnose validation failures.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeEphemerisResponse:
    out: DescribeEphemerisResponse = {}  # type: ignore[typeddict-item]
    if data.get("ephemerisId") is not None:
        out["ephemeris_id"] = data["ephemerisId"]
    if data.get("satelliteId") is not None:
        out["satellite_id"] = data["satelliteId"]
    if data.get("status") is not None:
        import capo_groundstation.types.ephemeris_status

        out["status"] = capo_groundstation.types.ephemeris_status._deserialize_json(
            data["status"]
        )
    if data.get("priority") is not None:
        out["priority"] = data["priority"]
    if data.get("creationTime") is not None:
        import capo_groundstation.types._prelude.timestamp

        out["creation_time"] = (
            capo_groundstation.types._prelude.timestamp._deserialize_json(
                data["creationTime"]
            )
        )
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("tags") is not None:
        import capo_groundstation.types.tags_map

        out["tags"] = capo_groundstation.types.tags_map._deserialize_json(data["tags"])
    if data.get("suppliedData") is not None:
        import capo_groundstation.types.ephemeris_type_description

        out["supplied_data"] = (
            capo_groundstation.types.ephemeris_type_description._deserialize_json(
                data["suppliedData"]
            )
        )
    if data.get("invalidReason") is not None:
        import capo_groundstation.types.ephemeris_invalid_reason

        out["invalid_reason"] = (
            capo_groundstation.types.ephemeris_invalid_reason._deserialize_json(
                data["invalidReason"]
            )
        )
    if data.get("errorReasons") is not None:
        import capo_groundstation.types.ephemeris_error_reason_list

        out["error_reasons"] = (
            capo_groundstation.types.ephemeris_error_reason_list._deserialize_json(
                data["errorReasons"]
            )
        )
    return out
