"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeStorageVirtualMachinePeersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.max_results
    import capo_fsx.types.next_token
    import capo_fsx.types.storage_virtual_machine_peer_filters
    import capo_fsx.types.storage_virtual_machine_peer_ids


class DescribeStorageVirtualMachinePeersRequest(TypedDict, closed=True):
    storage_virtual_machine_peer_ids: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_ids.StorageVirtualMachinePeerIds"
    ]
    """<p>The IDs of the SVM peers that you want to retrieve. If you also specify <code>Filters</code>, only SVM peers that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a <code>StorageVirtualMachinePeerNotFound</code> error occurs.</p>"""
    filters: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_filters.StorageVirtualMachinePeerFilters"
    ]
    """<p>The filters structure. The supported names are <code>file-system-id</code> or <code>storage-virtual-machine-id</code>.</p>"""
    max_results: NotRequired["capo_fsx.types.max_results.MaxResults"]
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeStorageVirtualMachinePeersRequest) -> dict:
    out: dict = {}
    if "storage_virtual_machine_peer_ids" in value:
        import capo_fsx.types.storage_virtual_machine_peer_ids

        out["StorageVirtualMachinePeerIds"] = (
            capo_fsx.types.storage_virtual_machine_peer_ids.serialize_aws_json_1_1(
                value["storage_virtual_machine_peer_ids"]
            )
        )
    if "filters" in value:
        import capo_fsx.types.storage_virtual_machine_peer_filters

        out["Filters"] = (
            capo_fsx.types.storage_virtual_machine_peer_filters.serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeStorageVirtualMachinePeersRequest:
    out: DescribeStorageVirtualMachinePeersRequest = {}  # type: ignore[typeddict-item]
    if data.get("StorageVirtualMachinePeerIds") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_ids

        out["storage_virtual_machine_peer_ids"] = (
            capo_fsx.types.storage_virtual_machine_peer_ids.deserialize_aws_json_1_1(
                data["StorageVirtualMachinePeerIds"]
            )
        )
    if data.get("Filters") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_filters

        out["filters"] = (
            capo_fsx.types.storage_virtual_machine_peer_filters.deserialize_aws_json_1_1(
                data["Filters"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
