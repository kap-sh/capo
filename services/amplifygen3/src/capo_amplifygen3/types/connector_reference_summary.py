"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ConnectorReferenceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_arn
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.connection_type_list
    import capo_amplifygen3.types.environment_arn
    import capo_amplifygen3.types.environment_name


class ConnectorReferenceSummary(TypedDict, closed=True):
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    environment_arn: "capo_amplifygen3.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of the environment.</p>"""
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    app_arn: "capo_amplifygen3.types.app_arn.AppArn"
    """<p>The Amazon Resource Name (ARN) of the app.</p>"""
    connection_types: "capo_amplifygen3.types.connection_type_list.ConnectionTypeList"
    """<p>The connection types used by the environment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ConnectorReferenceSummary) -> dict:
    out: dict = {}
    out["EnvironmentName"] = value["environment_name"]
    out["EnvironmentArn"] = value["environment_arn"]
    out["AppName"] = value["app_name"]
    out["AppArn"] = value["app_arn"]
    import capo_amplifygen3.types.connection_type_list

    out["ConnectionTypes"] = capo_amplifygen3.types.connection_type_list.serialize_json(
        value["connection_types"]
    )
    return out


def deserialize_json(data: dict) -> ConnectorReferenceSummary:
    out: ConnectorReferenceSummary = {}  # type: ignore[typeddict-item]
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("EnvironmentArn") is not None:
        out["environment_arn"] = data["EnvironmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("AppArn") is not None:
        out["app_arn"] = data["AppArn"]
    else:
        out["app_arn"] = ""
    if data.get("ConnectionTypes") is not None:
        import capo_amplifygen3.types.connection_type_list

        out["connection_types"] = (
            capo_amplifygen3.types.connection_type_list.deserialize_json(
                data["ConnectionTypes"]
            )
        )
    else:
        out["connection_types"] = []
    return out
