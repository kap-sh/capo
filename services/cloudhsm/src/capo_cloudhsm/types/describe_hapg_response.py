"""Generated from Smithy shape ``com.amazonaws.cloudhsm#DescribeHapgResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.cloud_hsm_object_state
    import capo_cloudhsm.types.hapg_arn
    import capo_cloudhsm.types.hsm_list
    import capo_cloudhsm.types.label
    import capo_cloudhsm.types.partition_serial_list
    import capo_cloudhsm.types.string
    import capo_cloudhsm.types.timestamp


class DescribeHapgResponse(TypedDict, closed=True):
    hapg_arn: NotRequired["capo_cloudhsm.types.hapg_arn.HapgArn"]
    """<p>The ARN of the high-availability partition group.</p>"""
    hapg_serial: NotRequired["capo_cloudhsm.types.string.String"]
    """<p>The serial number of the high-availability partition group.</p>"""
    hsms_last_action_failed: NotRequired["capo_cloudhsm.types.hsm_list.HsmList"]
    """<p></p>"""
    hsms_pending_deletion: NotRequired["capo_cloudhsm.types.hsm_list.HsmList"]
    """<p></p>"""
    hsms_pending_registration: NotRequired["capo_cloudhsm.types.hsm_list.HsmList"]
    """<p></p>"""
    label: NotRequired["capo_cloudhsm.types.label.Label"]
    """<p>The label for the high-availability partition group.</p>"""
    last_modified_timestamp: NotRequired["capo_cloudhsm.types.timestamp.Timestamp"]
    """<p>The date and time the high-availability partition group was last modified.</p>"""
    partition_serial_list: NotRequired[
        "capo_cloudhsm.types.partition_serial_list.PartitionSerialList"
    ]
    """<p>The list of partition serial numbers that belong to the high-availability partition group.</p>"""
    state: NotRequired["capo_cloudhsm.types.cloud_hsm_object_state.CloudHsmObjectState"]
    """<p>The state of the high-availability partition group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeHapgResponse:
    out: DescribeHapgResponse = {}  # type: ignore[typeddict-item]
    if data.get("HapgArn") is not None:
        out["hapg_arn"] = data["HapgArn"]
    if data.get("HapgSerial") is not None:
        out["hapg_serial"] = data["HapgSerial"]
    if data.get("HsmsLastActionFailed") is not None:
        import capo_cloudhsm.types.hsm_list

        out["hsms_last_action_failed"] = (
            capo_cloudhsm.types.hsm_list._deserialize_aws_json_1_1(
                data["HsmsLastActionFailed"]
            )
        )
    if data.get("HsmsPendingDeletion") is not None:
        import capo_cloudhsm.types.hsm_list

        out["hsms_pending_deletion"] = (
            capo_cloudhsm.types.hsm_list._deserialize_aws_json_1_1(
                data["HsmsPendingDeletion"]
            )
        )
    if data.get("HsmsPendingRegistration") is not None:
        import capo_cloudhsm.types.hsm_list

        out["hsms_pending_registration"] = (
            capo_cloudhsm.types.hsm_list._deserialize_aws_json_1_1(
                data["HsmsPendingRegistration"]
            )
        )
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("LastModifiedTimestamp") is not None:
        out["last_modified_timestamp"] = data["LastModifiedTimestamp"]
    if data.get("PartitionSerialList") is not None:
        import capo_cloudhsm.types.partition_serial_list

        out["partition_serial_list"] = (
            capo_cloudhsm.types.partition_serial_list._deserialize_aws_json_1_1(
                data["PartitionSerialList"]
            )
        )
    if data.get("State") is not None:
        import capo_cloudhsm.types.cloud_hsm_object_state

        out["state"] = (
            capo_cloudhsm.types.cloud_hsm_object_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    return out
