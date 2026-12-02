"""Generated from Smithy shape ``com.amazonaws.bedrock#ArchiveProjectResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_bedrock.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock.types.project_arn
    import capo_bedrock.types.project_data_retention
    import capo_bedrock.types.project_name
    import capo_bedrock.types.project_resource_id
    import capo_bedrock.types.project_status
    import capo_bedrock.types.timestamp


class ArchiveProjectResponse(TypedDict, closed=True):
    id: "capo_bedrock.types.project_resource_id.ProjectResourceId"
    """<p>The project ID. The account's default project uses <code>default</code>; a named project's generated ID starts with <code>proj_</code>.</p>"""
    arn: "capo_bedrock.types.project_arn.ProjectArn"
    """<p>The Amazon Resource Name (ARN) of the project.</p>"""
    name: "capo_bedrock.types.project_name.ProjectName"
    """<p>The project's display name. Project names do not have to be unique.</p>"""
    status: "capo_bedrock.types.project_status.ProjectStatus"
    """<p>The project's lifecycle status.</p>"""
    created_at: "capo_bedrock.types.timestamp.Timestamp"
    """<p>The time the project was created.</p>"""
    archived_at: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>The time the project was archived.</p>"""
    data_retention: "capo_bedrock.types.project_data_retention.ProjectDataRetention"
    """<p>The project's data retention setting. A mode of <code>inherit</code> defers to the account setting or model default.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ArchiveProjectResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    out["name"] = value["name"]
    import capo_bedrock.types.project_status

    out["status"] = capo_bedrock.types.project_status.serialize_json(value["status"])
    import capo_bedrock.types.timestamp

    out["createdAt"] = capo_bedrock.types.timestamp.serialize_json(value["created_at"])
    if "archived_at" in value:
        import capo_bedrock.types.timestamp

        out["archivedAt"] = capo_bedrock.types.timestamp.serialize_json(
            value["archived_at"]
        )
    import capo_bedrock.types.project_data_retention

    out["dataRetention"] = capo_bedrock.types.project_data_retention.serialize_json(
        value["data_retention"]
    )
    return out


def deserialize_json(data: dict) -> ArchiveProjectResponse:
    out: ArchiveProjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("status") is not None:
        import capo_bedrock.types.project_status

        out["status"] = capo_bedrock.types.project_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_bedrock.types.project_status.ProjectStatus", ""
        )
    if data.get("createdAt") is not None:
        import capo_bedrock.types.timestamp

        out["created_at"] = capo_bedrock.types.timestamp.deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("archivedAt") is not None:
        import capo_bedrock.types.timestamp

        out["archived_at"] = capo_bedrock.types.timestamp.deserialize_json(
            data["archivedAt"]
        )
    if data.get("dataRetention") is not None:
        import capo_bedrock.types.project_data_retention

        out["data_retention"] = (
            capo_bedrock.types.project_data_retention.deserialize_json(
                data["dataRetention"]
            )
        )
    else:
        raise DeserializationError("ArchiveProjectResponse.data_retention required")
    return out


def redact_sensitive(value: ArchiveProjectResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
