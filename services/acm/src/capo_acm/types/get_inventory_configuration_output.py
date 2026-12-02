"""Generated from Smithy shape ``com.amazonaws.acm#GetInventoryConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_acm.errors import DeserializationError

if TYPE_CHECKING:
    import capo_acm.types.inventory_configuration


class GetInventoryConfigurationOutput(TypedDict, closed=True):
    configuration: "capo_acm.types.inventory_configuration.InventoryConfiguration"
    """The organization's inventory configuration."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetInventoryConfigurationOutput) -> dict:
    out: dict = {}
    import capo_acm.types.inventory_configuration

    out["Configuration"] = (
        capo_acm.types.inventory_configuration.serialize_aws_json_1_1(
            value["configuration"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetInventoryConfigurationOutput:
    out: GetInventoryConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Configuration") is not None:
        import capo_acm.types.inventory_configuration

        out["configuration"] = (
            capo_acm.types.inventory_configuration.deserialize_aws_json_1_1(
                data["Configuration"]
            )
        )
    else:
        raise DeserializationError(
            "GetInventoryConfigurationOutput.configuration required"
        )
    return out
