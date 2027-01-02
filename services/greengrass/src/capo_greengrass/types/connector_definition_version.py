"""Generated from Smithy shape ``com.amazonaws.greengrass#ConnectorDefinitionVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_connector


class ConnectorDefinitionVersion(TypedDict, closed=True):
    connectors: NotRequired[
        "capo_greengrass.types.__list_of_connector.__listOfConnector"
    ]
    """A list of references to connectors in this version, with their corresponding configuration settings."""


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectorDefinitionVersion) -> dict:
    out: dict = {}
    if "connectors" in value:
        import capo_greengrass.types.__list_of_connector

        out["Connectors"] = capo_greengrass.types.__list_of_connector._serialize_json(
            value["connectors"]
        )
    return out


def _deserialize_json(data: dict) -> ConnectorDefinitionVersion:
    out: ConnectorDefinitionVersion = {}  # type: ignore[typeddict-item]
    if data.get("Connectors") is not None:
        import capo_greengrass.types.__list_of_connector

        out["connectors"] = capo_greengrass.types.__list_of_connector._deserialize_json(
            data["Connectors"]
        )
    return out
