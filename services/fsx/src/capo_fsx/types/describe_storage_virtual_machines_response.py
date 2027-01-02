"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeStorageVirtualMachinesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.next_token
    import capo_fsx.types.storage_virtual_machines


class DescribeStorageVirtualMachinesResponse(TypedDict, closed=True):
    storage_virtual_machines: NotRequired[
        "capo_fsx.types.storage_virtual_machines.StorageVirtualMachines"
    ]
    """<p>Returned after a successful <code>DescribeStorageVirtualMachines</code> operation, describing each SVM.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeStorageVirtualMachinesResponse:
    out: DescribeStorageVirtualMachinesResponse = {}  # type: ignore[typeddict-item]
    if data.get("StorageVirtualMachines") is not None:
        import capo_fsx.types.storage_virtual_machines

        out["storage_virtual_machines"] = (
            capo_fsx.types.storage_virtual_machines._deserialize_aws_json_1_1(
                data["StorageVirtualMachines"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
