"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#S3SynchronizedSource``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.date_timestamp
    import capo_agent_registry_control.types.s3_object_e_tag
    import capo_agent_registry_control.types.s3_object_version_id
    import capo_agent_registry_control.types.synchronized_source_url


class S3SynchronizedSource(TypedDict, closed=True):
    url: "capo_agent_registry_control.types.synchronized_source_url.SynchronizedSourceUrl"
    """<p>The source URL that the registry read.</p>"""
    synchronized_at: "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the registry read the source.</p>"""
    version_id: NotRequired[
        "capo_agent_registry_control.types.s3_object_version_id.S3ObjectVersionId"
    ]
    """<p>The version ID of the object that the registry read. Absent when the bucket isn't versioned.</p>"""
    e_tag: NotRequired["capo_agent_registry_control.types.s3_object_e_tag.S3ObjectETag"]
    """<p>The entity tag (ETag) of the object that the registry read, without quotes, when the object has no version ID. Not recorded for a SKILL.md source on a registry that is encrypted with a customer managed key.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: S3SynchronizedSource) -> dict:
    out: dict = {}
    out["url"] = value["url"]
    import capo_agent_registry_control.types.date_timestamp

    out["synchronizedAt"] = (
        capo_agent_registry_control.types.date_timestamp.serialize_json(
            value["synchronized_at"]
        )
    )
    if "version_id" in value:
        out["versionId"] = value["version_id"]
    if "e_tag" in value:
        out["eTag"] = value["e_tag"]
    return out


def deserialize_json(data: dict) -> S3SynchronizedSource:
    out: S3SynchronizedSource = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    else:
        out["url"] = ""
    if data.get("synchronizedAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["synchronized_at"] = (
            capo_agent_registry_control.types.date_timestamp.deserialize_json(
                data["synchronizedAt"]
            )
        )
    else:
        import datetime

        out["synchronized_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("versionId") is not None:
        out["version_id"] = data["versionId"]
    if data.get("eTag") is not None:
        out["e_tag"] = data["eTag"]
    return out


def redact_sensitive(value: S3SynchronizedSource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "url" in value:
        out["url"] = "*** Sensitive Data Redacted ***"
    return out
