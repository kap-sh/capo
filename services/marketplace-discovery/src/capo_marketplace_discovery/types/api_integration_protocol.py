"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiIntegrationProtocol``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_integration_protocol_type


class ApiIntegrationProtocol(TypedDict, closed=True):
    integration_protocol_type: "capo_marketplace_discovery.types.api_integration_protocol_type.ApiIntegrationProtocolType"
    """<p>The protocol type.</p>"""
    usage_instructions: "str"
    """<p>The instructions for using this protocol with the endpoint.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiIntegrationProtocol) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.api_integration_protocol_type

    out["integrationProtocolType"] = (
        capo_marketplace_discovery.types.api_integration_protocol_type.serialize_json(
            value["integration_protocol_type"]
        )
    )
    out["usageInstructions"] = value["usage_instructions"]
    return out


def deserialize_json(data: dict) -> ApiIntegrationProtocol:
    out: ApiIntegrationProtocol = {}  # type: ignore[typeddict-item]
    if data.get("integrationProtocolType") is not None:
        import capo_marketplace_discovery.types.api_integration_protocol_type

        out["integration_protocol_type"] = (
            capo_marketplace_discovery.types.api_integration_protocol_type.deserialize_json(
                data["integrationProtocolType"]
            )
        )
    else:
        import typing

        out["integration_protocol_type"] = typing.cast(
            "capo_marketplace_discovery.types.api_integration_protocol_type.ApiIntegrationProtocolType",
            "",
        )
    if data.get("usageInstructions") is not None:
        out["usage_instructions"] = data["usageInstructions"]
    else:
        out["usage_instructions"] = ""
    return out
