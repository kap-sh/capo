"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacitySize``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_size_type
    import capo_sagemaker.types.capacity_size_value


class CapacitySize(TypedDict, closed=True):
    type: NotRequired["capo_sagemaker.types.capacity_size_type.CapacitySizeType"]
    """<p>Specifies the endpoint capacity type.</p> <ul> <li> <p> <code>INSTANCE_COUNT</code>: The endpoint activates based on the number of instances.</p> </li> <li> <p> <code>CAPACITY_PERCENT</code>: The endpoint activates based on the specified percentage of capacity.</p> </li> </ul>"""
    value: NotRequired["capo_sagemaker.types.capacity_size_value.CapacitySizeValue"]
    """<p>Defines the capacity size, either as a number of instances or a capacity percentage.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CapacitySize) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_sagemaker.types.capacity_size_type

        out["Type"] = capo_sagemaker.types.capacity_size_type._serialize_aws_json_1_1(
            value["type"]
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> CapacitySize:
    out: CapacitySize = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_sagemaker.types.capacity_size_type

        out["type"] = capo_sagemaker.types.capacity_size_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
