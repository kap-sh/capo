"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.storage_virtual_machine_peer_filter_name
    import capo_fsx.types.storage_virtual_machine_peer_filter_values


class StorageVirtualMachinePeerFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_filter_name.StorageVirtualMachinePeerFilterName"
    ]
    """<p>The name for this filter.</p>"""
    values: NotRequired[
        "capo_fsx.types.storage_virtual_machine_peer_filter_values.StorageVirtualMachinePeerFilterValues"
    ]
    """<p>The values of the filter. These are all the values for any of the applied filters.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: StorageVirtualMachinePeerFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_fsx.types.storage_virtual_machine_peer_filter_name

        out["Name"] = (
            capo_fsx.types.storage_virtual_machine_peer_filter_name.serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "values" in value:
        import capo_fsx.types.storage_virtual_machine_peer_filter_values

        out["Values"] = (
            capo_fsx.types.storage_virtual_machine_peer_filter_values.serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> StorageVirtualMachinePeerFilter:
    out: StorageVirtualMachinePeerFilter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_filter_name

        out["name"] = (
            capo_fsx.types.storage_virtual_machine_peer_filter_name.deserialize_aws_json_1_1(
                data["Name"]
            )
        )
    if data.get("Values") is not None:
        import capo_fsx.types.storage_virtual_machine_peer_filter_values

        out["values"] = (
            capo_fsx.types.storage_virtual_machine_peer_filter_values.deserialize_aws_json_1_1(
                data["Values"]
            )
        )
    return out
