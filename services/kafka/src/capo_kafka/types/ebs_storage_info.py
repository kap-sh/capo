"""Generated from Smithy shape ``com.amazonaws.kafka#EBSStorageInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer_min1_max16384
    import capo_kafka.types.provisioned_throughput


class EBSStorageInfo(TypedDict, closed=True):
    provisioned_throughput: NotRequired[
        "capo_kafka.types.provisioned_throughput.ProvisionedThroughput"
    ]
    """<p>EBS volume provisioned throughput information.</p>"""
    volume_size: NotRequired[
        "capo_kafka.types.__integer_min1_max16384.__integerMin1Max16384"
    ]
    """<p>The size in GiB of the EBS volume for the data drive on each broker node.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EBSStorageInfo) -> dict:
    out: dict = {}
    if "provisioned_throughput" in value:
        import capo_kafka.types.provisioned_throughput

        out["provisionedThroughput"] = (
            capo_kafka.types.provisioned_throughput._serialize_json(
                value["provisioned_throughput"]
            )
        )
    if "volume_size" in value:
        out["volumeSize"] = value["volume_size"]
    return out


def _deserialize_json(data: dict) -> EBSStorageInfo:
    out: EBSStorageInfo = {}  # type: ignore[typeddict-item]
    if data.get("provisionedThroughput") is not None:
        import capo_kafka.types.provisioned_throughput

        out["provisioned_throughput"] = (
            capo_kafka.types.provisioned_throughput._deserialize_json(
                data["provisionedThroughput"]
            )
        )
    if data.get("volumeSize") is not None:
        out["volume_size"] = data["volumeSize"]
    return out
