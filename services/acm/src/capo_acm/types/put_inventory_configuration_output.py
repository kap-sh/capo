"""Generated from Smithy shape ``com.amazonaws.acm#PutInventoryConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_acm.errors import DeserializationError

if TYPE_CHECKING:
    import capo_acm.types.inventory_configuration


class PutInventoryConfigurationOutput(TypedDict, closed=True):
    configuration: "capo_acm.types.inventory_configuration.InventoryConfiguration"
    """The configuration as stored."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PutInventoryConfigurationOutput) -> dict:
    out: dict = {}
    import capo_acm.types.inventory_configuration

    out["Configuration"] = (
        capo_acm.types.inventory_configuration.serialize_aws_json_1_1(
            value["configuration"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> PutInventoryConfigurationOutput:
    out: PutInventoryConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Configuration") is not None:
        import capo_acm.types.inventory_configuration

        out["configuration"] = (
            capo_acm.types.inventory_configuration.deserialize_aws_json_1_1(
                data["Configuration"]
            )
        )
    else:
        raise DeserializationError(
            "PutInventoryConfigurationOutput.configuration required"
        )
    return out
