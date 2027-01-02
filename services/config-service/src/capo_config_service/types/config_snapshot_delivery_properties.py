"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigSnapshotDeliveryProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.maximum_execution_frequency


class ConfigSnapshotDeliveryProperties(TypedDict, closed=True):
    delivery_frequency: NotRequired[
        "capo_config_service.types.maximum_execution_frequency.MaximumExecutionFrequency"
    ]
    """<p>The frequency with which Config delivers configuration snapshots.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConfigSnapshotDeliveryProperties) -> dict:
    out: dict = {}
    if "delivery_frequency" in value:
        import capo_config_service.types.maximum_execution_frequency

        out["deliveryFrequency"] = (
            capo_config_service.types.maximum_execution_frequency._serialize_aws_json_1_1(
                value["delivery_frequency"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ConfigSnapshotDeliveryProperties:
    out: ConfigSnapshotDeliveryProperties = {}  # type: ignore[typeddict-item]
    if data.get("deliveryFrequency") is not None:
        import capo_config_service.types.maximum_execution_frequency

        out["delivery_frequency"] = (
            capo_config_service.types.maximum_execution_frequency._deserialize_aws_json_1_1(
                data["deliveryFrequency"]
            )
        )
    return out
