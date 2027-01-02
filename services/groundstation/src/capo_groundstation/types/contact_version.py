"""Generated from Smithy shape ``com.amazonaws.groundstation#ContactVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_groundstation.types.version_failure_reason_codes
    import capo_groundstation.types.version_id
    import capo_groundstation.types.version_status


class ContactVersion(TypedDict, closed=True):
    version_id: NotRequired["capo_groundstation.types.version_id.VersionId"]
    """<p>Version ID of a contact.</p>"""
    created: NotRequired["datetime.datetime"]
    """<p>Time the contact version was created in UTC.</p>"""
    activated: NotRequired["datetime.datetime"]
    """<p>Time the contact version was activated in UTC. A version is activated when it becomes the current active version of the contact.</p>"""
    superseded: NotRequired["datetime.datetime"]
    """<p>Time the contact version was superseded in UTC. A version is superseded when a newer version becomes active.</p>"""
    last_updated: NotRequired["datetime.datetime"]
    """<p>Time the contact version was last updated in UTC.</p>"""
    status: NotRequired["capo_groundstation.types.version_status.VersionStatus"]
    """<p>Status of the contact version.</p>"""
    failure_codes: NotRequired[
        "capo_groundstation.types.version_failure_reason_codes.VersionFailureReasonCodes"
    ]
    """<p>List of failure codes for the contact version.</p>"""
    failure_message: NotRequired["str"]
    """<p>Failure message for the contact version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactVersion:
    out: ContactVersion = {}  # type: ignore[typeddict-item]
    if data.get("versionId") is not None:
        out["version_id"] = data["versionId"]
    if data.get("created") is not None:
        import capo_groundstation.types._prelude.timestamp

        out["created"] = capo_groundstation.types._prelude.timestamp._deserialize_json(
            data["created"]
        )
    if data.get("activated") is not None:
        import capo_groundstation.types._prelude.timestamp

        out["activated"] = (
            capo_groundstation.types._prelude.timestamp._deserialize_json(
                data["activated"]
            )
        )
    if data.get("superseded") is not None:
        import capo_groundstation.types._prelude.timestamp

        out["superseded"] = (
            capo_groundstation.types._prelude.timestamp._deserialize_json(
                data["superseded"]
            )
        )
    if data.get("lastUpdated") is not None:
        import capo_groundstation.types._prelude.timestamp

        out["last_updated"] = (
            capo_groundstation.types._prelude.timestamp._deserialize_json(
                data["lastUpdated"]
            )
        )
    if data.get("status") is not None:
        import capo_groundstation.types.version_status

        out["status"] = capo_groundstation.types.version_status._deserialize_json(
            data["status"]
        )
    if data.get("failureCodes") is not None:
        import capo_groundstation.types.version_failure_reason_codes

        out["failure_codes"] = (
            capo_groundstation.types.version_failure_reason_codes._deserialize_json(
                data["failureCodes"]
            )
        )
    if data.get("failureMessage") is not None:
        out["failure_message"] = data["failureMessage"]
    return out
