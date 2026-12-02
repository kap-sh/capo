"""Generated from Smithy shape ``com.amazonaws.fsx#CreateFileSystemLustreMetadataConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.metadata_configuration_mode
    import capo_fsx.types.metadata_iops


class CreateFileSystemLustreMetadataConfiguration(TypedDict, closed=True):
    iops: NotRequired["capo_fsx.types.metadata_iops.MetadataIops"]
    """<p>(USER_PROVISIONED mode only) Specifies the number of Metadata IOPS to provision for the file system. This parameter sets the maximum rate of metadata disk IOPS supported by the file system.</p> <ul> <li> <p>For SSD file systems, valid values are <code>1500</code>, <code>3000</code>, <code>6000</code>, <code>12000</code>, and multiples of <code>12000</code> up to a maximum of <code>192000</code>.</p> </li> <li> <p>For Intelligent-Tiering file systems, valid values are <code>1500</code>, <code>3000</code>, <code>6000</code>, <code>12000</code>, and multiples of <code>12000</code> up to a maximum of <code>192000</code>.</p> </li> </ul> <p>You can't provision fewer Metadata IOPS than AUTOMATIC mode provisions for your file system.</p> <note> <p> <code>Iops</code> doesn’t have a default value. If you're using USER_PROVISIONED mode, you can choose to specify a valid value. If you're using AUTOMATIC mode, you cannot specify a value because FSx for Lustre automatically sets the value based on your file system's storage capacity for SSD file systems, and on throughput capacity for Intelligent-Tiering file systems. </p> </note>"""
    mode: NotRequired[
        "capo_fsx.types.metadata_configuration_mode.MetadataConfigurationMode"
    ]
    """<p>The metadata configuration mode for provisioning Metadata IOPS for an FSx for Lustre file system using a <code>PERSISTENT_2</code> deployment type.</p> <ul> <li> <p>In AUTOMATIC mode, FSx for Lustre provisions and scales Metadata IOPS for you. For SSD file systems, the number is based on storage capacity. For Intelligent-Tiering file systems, it is based on throughput capacity.</p> </li> <li> <p>In USER_PROVISIONED mode, you specify the number of Metadata IOPS to provision for your file system.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateFileSystemLustreMetadataConfiguration) -> dict:
    out: dict = {}
    if "iops" in value:
        out["Iops"] = value["iops"]
    if "mode" in value:
        import capo_fsx.types.metadata_configuration_mode

        out["Mode"] = capo_fsx.types.metadata_configuration_mode.serialize_aws_json_1_1(
            value["mode"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateFileSystemLustreMetadataConfiguration:
    out: CreateFileSystemLustreMetadataConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Iops") is not None:
        out["iops"] = data["Iops"]
    if data.get("Mode") is not None:
        import capo_fsx.types.metadata_configuration_mode

        out["mode"] = (
            capo_fsx.types.metadata_configuration_mode.deserialize_aws_json_1_1(
                data["Mode"]
            )
        )
    return out
