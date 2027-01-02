"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeStorageVirtualMachinePeersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.next_token
    import capo_fsx.types.storage_virtual_machine_peers


class DescribeStorageVirtualMachinePeersResponse(TypedDict, closed=True):
    storage_virtual_machine_peers: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peers.StorageVirtualMachinePeers"
    ]
    """<p>Describes each SVM peer returned by the <code>DescribeStorageVirtualMachinePeers</code> operation.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeStorageVirtualMachinePeersResponse:
    out: DescribeStorageVirtualMachinePeersResponse = {}  # type: ignore[typeddict-item]
    if data.get("StorageVirtualMachinePeers") is not None:
        import capo_fsx.types.storage_virtual_machine_peers

        out["storage_virtual_machine_peers"] = (
            capo_fsx.types.storage_virtual_machine_peers._deserialize_aws_json_1_1(
                data["StorageVirtualMachinePeers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
