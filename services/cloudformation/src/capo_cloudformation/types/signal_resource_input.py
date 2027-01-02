"""Generated from Smithy shape ``com.amazonaws.cloudformation#SignalResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.logical_resource_id
    import capo_cloudformation.types.resource_signal_status
    import capo_cloudformation.types.resource_signal_unique_id
    import capo_cloudformation.types.stack_name_or_id


class SignalResourceInput(TypedDict, closed=True):
    stack_name: NotRequired["capo_cloudformation.types.stack_name_or_id.StackNameOrId"]
    """<p>The stack name or unique stack ID that includes the resource that you want to signal.</p>"""
    logical_resource_id: NotRequired[
        "capo_cloudformation.types.logical_resource_id.LogicalResourceId"
    ]
    """<p>The logical ID of the resource that you want to signal. The logical ID is the name of the resource that given in the template.</p>"""
    unique_id: NotRequired[
        "capo_cloudformation.types.resource_signal_unique_id.ResourceSignalUniqueId"
    ]
    """<p>A unique ID of the signal. When you signal Amazon EC2 instances or Auto Scaling groups, specify the instance ID that you are signaling as the unique ID. If you send multiple signals to a single resource (such as signaling a wait condition), each signal requires a different unique ID.</p>"""
    status: NotRequired[
        "capo_cloudformation.types.resource_signal_status.ResourceSignalStatus"
    ]
    """<p>The status of the signal, which is either success or failure. A failure signal causes CloudFormation to immediately fail the stack creation or update.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SignalResourceInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "stack_name" in value:
        pairs.append((f"{key_prefix}StackName", str(value["stack_name"])))
    if "logical_resource_id" in value:
        pairs.append(
            (f"{key_prefix}LogicalResourceId", str(value["logical_resource_id"]))
        )
    if "unique_id" in value:
        pairs.append((f"{key_prefix}UniqueId", str(value["unique_id"])))
    if "status" in value:
        import capo_cloudformation.types.resource_signal_status

        capo_cloudformation.types.resource_signal_status._serialize_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
