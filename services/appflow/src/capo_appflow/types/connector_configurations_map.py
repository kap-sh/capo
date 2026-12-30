"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorConfigurationsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.connector_configuration
    import capo_appflow.types.connector_type

ConnectorConfigurationsMap: TypeAlias = dict[
    "capo_appflow.types.connector_type.ConnectorType",
    "capo_appflow.types.connector_configuration.ConnectorConfiguration",
]


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> ConnectorConfigurationsMap:
    out: ConnectorConfigurationsMap = {}
    for key, value in data.items():
        import capo_appflow.types.connector_type

        if value is None:
            continue
        import capo_appflow.types.connector_configuration

        out[capo_appflow.types.connector_type.deserialize_json(key)] = (
            capo_appflow.types.connector_configuration.deserialize_json(value)
        )
    return out
