"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#AuroraDbClusterStorageConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class AuroraDbClusterStorageConfiguration(TypedDict, closed=True):
    storage_type: NotRequired["str"]
    """<p>The storage type to associate with the Aurora DB cluster.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AuroraDbClusterStorageConfiguration:
    out: AuroraDbClusterStorageConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("storageType") is not None:
        out["storage_type"] = data["storageType"]
    return out
