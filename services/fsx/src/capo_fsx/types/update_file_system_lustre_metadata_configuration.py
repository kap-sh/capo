"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateFileSystemLustreMetadataConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.metadata_configuration_mode
    import capo_fsx.types.metadata_iops


class UpdateFileSystemLustreMetadataConfiguration(TypedDict, closed=True):
    iops: NotRequired["capo_fsx.types.metadata_iops.MetadataIops"]
    """<p>(USER_PROVISIONED mode only) Specifies the number of Metadata IOPS to provision for your file system.</p> <ul> <li> <p>For SSD file systems, valid values are <code>1500</code>, <code>3000</code>, <code>6000</code>, <code>12000</code>, and multiples of <code>12000</code> up to a maximum of <code>192000</code>.</p> </li> <li> <p>For Intelligent-Tiering file systems, valid values are <code>1500</code>, <code>3000</code>, <code>6000</code>, <code>12000</code>, and multiples of <code>12000</code> up to a maximum of <code>192000</code>.</p> </li> </ul> <p>The value you provide must be greater than or equal to the current number of Metadata IOPS provisioned for the file system. You can't provision fewer Metadata IOPS than AUTOMATIC mode provisions for your file system.</p>"""
    mode: NotRequired[
        "capo_fsx.types.metadata_configuration_mode.MetadataConfigurationMode"
    ]
    """<p>The metadata configuration mode for provisioning Metadata IOPS for an FSx for Lustre file system using a <code>PERSISTENT_2</code> deployment type.</p> <ul> <li> <p>To increase the Metadata IOPS or to switch from AUTOMATIC mode, specify <code>USER_PROVISIONED</code> as the value for this parameter. Then use the Iops parameter to provide a Metadata IOPS value that is greater than or equal to the current number of Metadata IOPS provisioned for the file system.</p> </li> <li> <p>To switch from USER_PROVISIONED mode, specify <code>AUTOMATIC</code> as the value for this parameter, but do not input a value for Iops.</p> <note> <ul> <li> <p>FSx for Lustre rejects a switch to AUTOMATIC mode when your current Metadata IOPS value is greater than what AUTOMATIC mode provisions, because decreasing Metadata IOPS is not supported. To unblock the switch, increase storage capacity for SSD file systems, or throughput capacity for Intelligent-Tiering file systems, until AUTOMATIC mode provisions at least your current Metadata IOPS.</p> </li> </ul> </note> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateFileSystemLustreMetadataConfiguration) -> dict:
    out: dict = {}
    if "iops" in value:
        out["Iops"] = value["iops"]
    if "mode" in value:
        import capo_fsx.types.metadata_configuration_mode

        out["Mode"] = capo_fsx.types.metadata_configuration_mode.serialize_aws_json_1_1(
            value["mode"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateFileSystemLustreMetadataConfiguration:
    out: UpdateFileSystemLustreMetadataConfiguration = {}  # type: ignore[typeddict-item]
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
