"""Generated from Smithy shape ``com.amazonaws.opensearch#StorageTypeLimit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.limit_name
    import capo_opensearch.types.limit_value_list


class StorageTypeLimit(TypedDict, closed=True):
    limit_name: NotRequired["capo_opensearch.types.limit_name.LimitName"]
    """<p> Name of storage limits that are applicable for the given storage type. If <code>StorageType</code> is <code>ebs</code>, the following options are available:</p> <ul> <li> <p> <b>MinimumVolumeSize</b> - Minimum volume size that is available for the given storage type. Can be empty if not applicable.</p> </li> <li> <p> <b>MaximumVolumeSize</b> - Maximum volume size that is available for the given storage type. Can be empty if not applicable.</p> </li> <li> <p> <b>MaximumIops</b> - Maximum amount of IOPS that is available for the given the storage type. Can be empty if not applicable.</p> </li> <li> <p> <b>MinimumIops</b> - Minimum amount of IOPS that is available for the given the storage type. Can be empty if not applicable.</p> </li> <li> <p> <b>MaximumThroughput</b> - Maximum amount of throughput that is available for the given the storage type. Can be empty if not applicable.</p> </li> <li> <p> <b>MinimumThroughput</b> - Minimum amount of throughput that is available for the given the storage type. Can be empty if not applicable.</p> </li> </ul>"""
    limit_values: NotRequired["capo_opensearch.types.limit_value_list.LimitValueList"]
    """<p>The limit values.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StorageTypeLimit:
    out: StorageTypeLimit = {}  # type: ignore[typeddict-item]
    if data.get("LimitName") is not None:
        out["limit_name"] = data["LimitName"]
    if data.get("LimitValues") is not None:
        import capo_opensearch.types.limit_value_list

        out["limit_values"] = capo_opensearch.types.limit_value_list._deserialize_json(
            data["LimitValues"]
        )
    return out
