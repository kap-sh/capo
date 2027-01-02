"""Generated from Smithy shape ``com.amazonaws.securitylake#DataLakeLifecycleTransition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.data_lake_storage_class


class DataLakeLifecycleTransition(TypedDict, closed=True):
    storage_class: NotRequired[
        "capo_securitylake.types.data_lake_storage_class.DataLakeStorageClass"
    ]
    """<p>The range of storage classes that you can choose from based on the data access, resiliency, and cost requirements of your workloads.</p>"""
    days: NotRequired["int"]
    """<p>Number of days before data transitions to a different S3 Storage Class in the Amazon Security Lake object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataLakeLifecycleTransition) -> dict:
    out: dict = {}
    if "storage_class" in value:
        out["storageClass"] = value["storage_class"]
    if "days" in value:
        out["days"] = value["days"]
    return out


def _deserialize_json(data: dict) -> DataLakeLifecycleTransition:
    out: DataLakeLifecycleTransition = {}  # type: ignore[typeddict-item]
    if data.get("storageClass") is not None:
        out["storage_class"] = data["storageClass"]
    if data.get("days") is not None:
        out["days"] = data["days"]
    return out
