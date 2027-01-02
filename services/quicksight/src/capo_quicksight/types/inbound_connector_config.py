"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.inbound_connector_type


class InboundConnectorConfig(TypedDict, closed=True):
    inbound_connector_type: (
        "capo_quicksight.types.inbound_connector_type.InboundConnectorType"
    )
    """<p>The type of the inbound connector. You can't change the type after the connector is created.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InboundConnectorConfig) -> dict:
    out: dict = {}
    import capo_quicksight.types.inbound_connector_type

    out["InboundConnectorType"] = (
        capo_quicksight.types.inbound_connector_type._serialize_json(
            value["inbound_connector_type"]
        )
    )
    return out


def _deserialize_json(data: dict) -> InboundConnectorConfig:
    out: InboundConnectorConfig = {}  # type: ignore[typeddict-item]
    if data.get("InboundConnectorType") is not None:
        import capo_quicksight.types.inbound_connector_type

        out["inbound_connector_type"] = (
            capo_quicksight.types.inbound_connector_type._deserialize_json(
                data["InboundConnectorType"]
            )
        )
    else:
        import typing

        out["inbound_connector_type"] = typing.cast(
            "capo_quicksight.types.inbound_connector_type.InboundConnectorType", ""
        )
    return out
