"""Generated from Smithy shape ``com.amazonaws.macie2#UserPausedDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.__timestamp_iso8601


class UserPausedDetails(TypedDict, closed=True):
    job_expires_at: NotRequired[
        "capo_macie2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time, in UTC and extended ISO 8601 format, when the job or job run will expire and be cancelled if you don't resume it first.</p>"""
    job_imminent_expiration_health_event_arn: NotRequired[
        "capo_macie2.types.__string.__string"
    ]
    """<p>The Amazon Resource Name (ARN) of the Health event that Amazon Macie sent to notify you of the job or job run's pending expiration and cancellation. This value is null if a job has been paused for less than 23 days.</p>"""
    job_paused_at: NotRequired[
        "capo_macie2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time, in UTC and extended ISO 8601 format, when you paused the job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserPausedDetails:
    out: UserPausedDetails = {}  # type: ignore[typeddict-item]
    if data.get("jobExpiresAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["job_expires_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["jobExpiresAt"]
        )
    if data.get("jobImminentExpirationHealthEventArn") is not None:
        out["job_imminent_expiration_health_event_arn"] = data[
            "jobImminentExpirationHealthEventArn"
        ]
    if data.get("jobPausedAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["job_paused_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["jobPausedAt"]
        )
    return out
