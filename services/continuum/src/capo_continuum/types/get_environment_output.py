"""Generated from Smithy shape ``com.amazonaws.continuum#GetEnvironmentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.environment_arn
    import capo_continuum.types.environment_configuration_details
    import capo_continuum.types.environment_id
    import capo_continuum.types.environment_name
    import capo_continuum.types.environment_status
    import capo_continuum.types.environment_status_message
    import capo_continuum.types.tag_map


class GetEnvironmentOutput(TypedDict, closed=True):
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    environment_arn: "capo_continuum.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of the environment.</p>"""
    name: "capo_continuum.types.environment_name.EnvironmentName"
    """<p>The name of the resource.</p>"""
    status: "capo_continuum.types.environment_status.EnvironmentStatus"
    """<p>The current status of the resource.</p>"""
    status_message: NotRequired[
        "capo_continuum.types.environment_status_message.EnvironmentStatusMessage"
    ]
    """<p>The status Message.</p>"""
    status_updated_at: "datetime.datetime"
    """<p>The status Updated At.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the resource was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The timestamp when the resource was last updated.</p>"""
    configuration: "capo_continuum.types.environment_configuration_details.EnvironmentConfigurationDetails"
    """<p>The configuration.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """The tags on the environment."""


# --- restJson1 ser/de ---
def serialize_json(value: GetEnvironmentOutput) -> dict:
    out: dict = {}
    out["environmentId"] = value["environment_id"]
    out["environmentArn"] = value["environment_arn"]
    out["name"] = value["name"]
    import capo_continuum.types.environment_status

    out["status"] = capo_continuum.types.environment_status.serialize_json(
        value["status"]
    )
    if "status_message" in value:
        out["statusMessage"] = value["status_message"]
    import capo_continuum._protocol.serialize

    out["statusUpdatedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["status_updated_at"]
    )
    import capo_continuum._protocol.serialize

    out["createdAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    import capo_continuum._protocol.serialize

    out["updatedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["updated_at"]
    )
    import capo_continuum.types.environment_configuration_details

    out["configuration"] = (
        capo_continuum.types.environment_configuration_details.serialize_json(
            value["configuration"]
        )
    )
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> GetEnvironmentOutput:
    out: GetEnvironmentOutput = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("status") is not None:
        import capo_continuum.types.environment_status

        out["status"] = capo_continuum.types.environment_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_continuum.types.environment_status.EnvironmentStatus", ""
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("statusUpdatedAt") is not None:
        import datetime

        out["status_updated_at"] = datetime.datetime.fromisoformat(
            data["statusUpdatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["status_updated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("configuration") is not None:
        import capo_continuum.types.environment_configuration_details

        out["configuration"] = (
            capo_continuum.types.environment_configuration_details.deserialize_json(
                data["configuration"]
            )
        )
    else:
        raise DeserializationError("GetEnvironmentOutput.configuration required")
    if data.get("tags") is not None:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.deserialize_json(data["tags"])
    return out
