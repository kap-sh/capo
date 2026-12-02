"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetIntegrationConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.connection_id
    import capo_amplifygen3.types.environment_arn
    import capo_amplifygen3.types.integration_arn
    import capo_amplifygen3.types.integration_name


class GetIntegrationConnectionResponse(TypedDict, closed=True):
    connection_id: "capo_amplifygen3.types.connection_id.ConnectionId"
    """<p>The ID of the integration connection.</p>"""
    integration_name: "capo_amplifygen3.types.integration_name.IntegrationName"
    """<p>The name of the integration.</p>"""
    integration_arn: "capo_amplifygen3.types.integration_arn.IntegrationArn"
    """<p>The Amazon Resource Name (ARN) of the integration.</p>"""
    environment_arn: "capo_amplifygen3.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of the environment.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the integration connection was created. The value is in ISO-8601 format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time at which the integration connection was last updated. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIntegrationConnectionResponse) -> dict:
    out: dict = {}
    out["ConnectionId"] = value["connection_id"]
    out["IntegrationName"] = value["integration_name"]
    out["IntegrationArn"] = value["integration_arn"]
    out["EnvironmentArn"] = value["environment_arn"]
    import capo_amplifygen3.types._prelude.timestamp

    out["CreatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "updated_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["UpdatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> GetIntegrationConnectionResponse:
    out: GetIntegrationConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionId") is not None:
        out["connection_id"] = data["ConnectionId"]
    else:
        out["connection_id"] = ""
    if data.get("IntegrationName") is not None:
        out["integration_name"] = data["IntegrationName"]
    else:
        out["integration_name"] = ""
    if data.get("IntegrationArn") is not None:
        out["integration_arn"] = data["IntegrationArn"]
    else:
        out["integration_arn"] = ""
    if data.get("EnvironmentArn") is not None:
        out["environment_arn"] = data["EnvironmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    return out
