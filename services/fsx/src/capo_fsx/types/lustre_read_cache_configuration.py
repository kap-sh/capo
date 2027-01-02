"""Generated from Smithy shape ``com.amazonaws.fsx#LustreReadCacheConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.lustre_read_cache_sizing_mode
    import capo_fsx.types.storage_capacity


class LustreReadCacheConfiguration(TypedDict, closed=True):
    sizing_mode: NotRequired[
        "capo_fsx.types.lustre_read_cache_sizing_mode.LustreReadCacheSizingMode"
    ]
    """<p> Specifies how the provisioned SSD read cache is sized, as follows: </p> <ul> <li> <p>Set to <code>NO_CACHE</code> if you do not want to use an SSD read cache with your Intelligent-Tiering file system.</p> </li> <li> <p>Set to <code>USER_PROVISIONED</code> to specify the exact size of your SSD read cache.</p> </li> <li> <p>Set to <code>PROPORTIONAL_TO_THROUGHPUT_CAPACITY</code> to have your SSD read cache automatically sized based on your throughput capacity.</p> </li> </ul>"""
    size_gi_b: NotRequired["capo_fsx.types.storage_capacity.StorageCapacity"]
    """<p> Required if <code>SizingMode</code> is set to <code>USER_PROVISIONED</code>. Specifies the size of the file system's SSD read cache, in gibibytes (GiB). </p> <p>The SSD read cache size is distributed across provisioned file servers in your file system. Intelligent-Tiering file systems support a minimum of 8 GiB and maximum of 32768 GiB for SSD read cache size for every 1000 MBps of throughput capacity provisioned.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LustreReadCacheConfiguration) -> dict:
    out: dict = {}
    if "sizing_mode" in value:
        import capo_fsx.types.lustre_read_cache_sizing_mode

        out["SizingMode"] = (
            capo_fsx.types.lustre_read_cache_sizing_mode._serialize_aws_json_1_1(
                value["sizing_mode"]
            )
        )
    if "size_gi_b" in value:
        out["SizeGiB"] = value["size_gi_b"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> LustreReadCacheConfiguration:
    out: LustreReadCacheConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("SizingMode") is not None:
        import capo_fsx.types.lustre_read_cache_sizing_mode

        out["sizing_mode"] = (
            capo_fsx.types.lustre_read_cache_sizing_mode._deserialize_aws_json_1_1(
                data["SizingMode"]
            )
        )
    if data.get("SizeGiB") is not None:
        out["size_gi_b"] = data["SizeGiB"]
    return out
