"""Generated from Smithy shape ``com.amazonaws.fsx#S3AccessPointAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.creation_time
    import capo_fsx.types.lifecycle_transition_reason
    import capo_fsx.types.s3_access_point
    import capo_fsx.types.s3_access_point_attachment_lifecycle
    import capo_fsx.types.s3_access_point_attachment_name
    import capo_fsx.types.s3_access_point_attachment_type
    import capo_fsx.types.s3_access_point_ontap_configuration
    import capo_fsx.types.s3_access_point_open_zfs_configuration


class S3AccessPointAttachment(TypedDict, closed=True):
    lifecycle: NotRequired[
        "capo_fsx.types.s3_access_point_attachment_lifecycle.S3AccessPointAttachmentLifecycle"
    ]
    """<p>The lifecycle status of the S3 access point attachment. The lifecycle can have the following values:</p> <ul> <li> <p>AVAILABLE - the S3 access point attachment is available for use</p> </li> <li> <p>CREATING - Amazon FSx is creating the S3 access point and attachment</p> </li> <li> <p>DELETING - Amazon FSx is deleting the S3 access point and attachment</p> </li> <li> <p>FAILED - The S3 access point attachment is in a failed state. Delete and detach the S3 access point attachment, and create a new one.</p> </li> <li> <p>MISCONFIGURED - The S3 access point attachment has a configuration issue that prevents it from serving requests. Amazon FSx periodically checks for this condition and automatically returns the access point to AVAILABLE when the issue is resolved.</p> </li> <li> <p>UPDATING - Amazon FSx is updating the S3 access point attachment</p> </li> </ul>"""
    lifecycle_transition_reason: NotRequired[
        "capo_fsx.types.lifecycle_transition_reason.LifecycleTransitionReason"
    ]
    creation_time: NotRequired["capo_fsx.types.creation_time.CreationTime"]
    name: NotRequired[
        "capo_fsx.types.s3_access_point_attachment_name.S3AccessPointAttachmentName"
    ]
    """<p>The name of the S3 access point attachment; also used for the name of the S3 access point.</p>"""
    type: NotRequired[
        "capo_fsx.types.s3_access_point_attachment_type.S3AccessPointAttachmentType"
    ]
    """<p>The type of Amazon FSx volume that the S3 access point is attached to. </p>"""
    open_zfs_configuration: NotRequired[
        "capo_fsx.types.s3_access_point_open_zfs_configuration.S3AccessPointOpenZFSConfiguration"
    ]
    """<p>The OpenZFSConfiguration of the S3 access point attachment.</p>"""
    ontap_configuration: NotRequired[
        "capo_fsx.types.s3_access_point_ontap_configuration.S3AccessPointOntapConfiguration"
    ]
    """<p>The ONTAP configuration of the S3 access point attachment.</p>"""
    s3_access_point: NotRequired["capo_fsx.types.s3_access_point.S3AccessPoint"]
    """<p>The S3 access point configuration of the S3 access point attachment.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: S3AccessPointAttachment) -> dict:
    out: dict = {}
    if "lifecycle" in value:
        import capo_fsx.types.s3_access_point_attachment_lifecycle

        out["Lifecycle"] = (
            capo_fsx.types.s3_access_point_attachment_lifecycle.serialize_aws_json_1_1(
                value["lifecycle"]
            )
        )
    if "lifecycle_transition_reason" in value:
        import capo_fsx.types.lifecycle_transition_reason

        out["LifecycleTransitionReason"] = (
            capo_fsx.types.lifecycle_transition_reason.serialize_aws_json_1_1(
                value["lifecycle_transition_reason"]
            )
        )
    if "creation_time" in value:
        import capo_fsx.types.creation_time

        out["CreationTime"] = capo_fsx.types.creation_time.serialize_aws_json_1_1(
            value["creation_time"]
        )
    if "name" in value:
        out["Name"] = value["name"]
    if "type" in value:
        import capo_fsx.types.s3_access_point_attachment_type

        out["Type"] = (
            capo_fsx.types.s3_access_point_attachment_type.serialize_aws_json_1_1(
                value["type"]
            )
        )
    if "open_zfs_configuration" in value:
        import capo_fsx.types.s3_access_point_open_zfs_configuration

        out["OpenZFSConfiguration"] = (
            capo_fsx.types.s3_access_point_open_zfs_configuration.serialize_aws_json_1_1(
                value["open_zfs_configuration"]
            )
        )
    if "ontap_configuration" in value:
        import capo_fsx.types.s3_access_point_ontap_configuration

        out["OntapConfiguration"] = (
            capo_fsx.types.s3_access_point_ontap_configuration.serialize_aws_json_1_1(
                value["ontap_configuration"]
            )
        )
    if "s3_access_point" in value:
        import capo_fsx.types.s3_access_point

        out["S3AccessPoint"] = capo_fsx.types.s3_access_point.serialize_aws_json_1_1(
            value["s3_access_point"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> S3AccessPointAttachment:
    out: S3AccessPointAttachment = {}  # type: ignore[typeddict-item]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.s3_access_point_attachment_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.s3_access_point_attachment_lifecycle.deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    if data.get("LifecycleTransitionReason") is not None:
        import capo_fsx.types.lifecycle_transition_reason

        out["lifecycle_transition_reason"] = (
            capo_fsx.types.lifecycle_transition_reason.deserialize_aws_json_1_1(
                data["LifecycleTransitionReason"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_fsx.types.creation_time

        out["creation_time"] = capo_fsx.types.creation_time.deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_fsx.types.s3_access_point_attachment_type

        out["type"] = (
            capo_fsx.types.s3_access_point_attachment_type.deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("OpenZFSConfiguration") is not None:
        import capo_fsx.types.s3_access_point_open_zfs_configuration

        out["open_zfs_configuration"] = (
            capo_fsx.types.s3_access_point_open_zfs_configuration.deserialize_aws_json_1_1(
                data["OpenZFSConfiguration"]
            )
        )
    if data.get("OntapConfiguration") is not None:
        import capo_fsx.types.s3_access_point_ontap_configuration

        out["ontap_configuration"] = (
            capo_fsx.types.s3_access_point_ontap_configuration.deserialize_aws_json_1_1(
                data["OntapConfiguration"]
            )
        )
    if data.get("S3AccessPoint") is not None:
        import capo_fsx.types.s3_access_point

        out["s3_access_point"] = (
            capo_fsx.types.s3_access_point.deserialize_aws_json_1_1(
                data["S3AccessPoint"]
            )
        )
    return out
