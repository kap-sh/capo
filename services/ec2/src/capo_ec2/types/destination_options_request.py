"""Generated from Smithy shape ``com.amazonaws.ec2#DestinationOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.destination_file_format


class DestinationOptionsRequest(TypedDict, closed=True):
    file_format: NotRequired[
        "capo_ec2.types.destination_file_format.DestinationFileFormat"
    ]
    """<p>The format for the flow log. The default is <code>plain-text</code>.</p>"""
    hive_compatible_partitions: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to use Hive-compatible prefixes for flow logs stored in Amazon S3. The default is <code>false</code>.</p>"""
    per_hour_partition: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to partition the flow log per hour. This reduces the cost and response time for queries. The default is <code>false</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DestinationOptionsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "file_format" in value:
        import capo_ec2.types.destination_file_format

        capo_ec2.types.destination_file_format._serialize_ec2_query(
            value["file_format"], pairs, f"{key_prefix}FileFormat"
        )
    if "hive_compatible_partitions" in value:
        pairs.append(
            (
                f"{key_prefix}HiveCompatiblePartitions",
                "true" if value["hive_compatible_partitions"] else "false",
            )
        )
    if "per_hour_partition" in value:
        pairs.append(
            (
                f"{key_prefix}PerHourPartition",
                "true" if value["per_hour_partition"] else "false",
            )
        )
