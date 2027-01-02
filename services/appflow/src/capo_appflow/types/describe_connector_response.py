"""Generated from Smithy shape ``com.amazonaws.appflow#DescribeConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.connector_configuration


class DescribeConnectorResponse(TypedDict, closed=True):
    connector_configuration: NotRequired[
        "capo_appflow.types.connector_configuration.ConnectorConfiguration"
    ]
    """<p>Configuration info of all the connectors that the user requested.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeConnectorResponse:
    out: DescribeConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("connectorConfiguration") is not None:
        import capo_appflow.types.connector_configuration

        out["connector_configuration"] = (
            capo_appflow.types.connector_configuration._deserialize_json(
                data["connectorConfiguration"]
            )
        )
    return out
