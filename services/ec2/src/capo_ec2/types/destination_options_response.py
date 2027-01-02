"""Generated from Smithy shape ``com.amazonaws.ec2#DestinationOptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.destination_file_format


class DestinationOptionsResponse(TypedDict, closed=True):
    file_format: NotRequired[
        "capo_ec2.types.destination_file_format.DestinationFileFormat"
    ]
    """<p>The format for the flow log.</p>"""
    hive_compatible_partitions: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to use Hive-compatible prefixes for flow logs stored in Amazon S3.</p>"""
    per_hour_partition: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to partition the flow log per hour.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DestinationOptionsResponse:
    out: DestinationOptionsResponse = {}  # type: ignore[typeddict-item]
    child_file_format = el.find("fileFormat")
    if child_file_format is not None:
        import capo_ec2.types.destination_file_format

        out["file_format"] = (
            capo_ec2.types.destination_file_format._deserialize_ec2_query(
                child_file_format
            )
        )
    child_hive_compatible_partitions = el.find("hiveCompatiblePartitions")
    if child_hive_compatible_partitions is not None:
        out["hive_compatible_partitions"] = (
            child_hive_compatible_partitions.text or ""
        ).lower() == "true"
    child_per_hour_partition = el.find("perHourPartition")
    if child_per_hour_partition is not None:
        out["per_hour_partition"] = (
            child_per_hour_partition.text or ""
        ).lower() == "true"
    return out
