"""Generated from Smithy shape ``com.amazonaws.sagemaker#ManagedConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.managed_storage_type


class ManagedConfiguration(TypedDict, closed=True):
    managed_storage_type: NotRequired[
        "capo_sagemaker.types.managed_storage_type.ManagedStorageType"
    ]
    """<p>The storage type of the model package.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ManagedConfiguration) -> dict:
    out: dict = {}
    if "managed_storage_type" in value:
        import capo_sagemaker.types.managed_storage_type

        out["ManagedStorageType"] = (
            capo_sagemaker.types.managed_storage_type._serialize_aws_json_1_1(
                value["managed_storage_type"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ManagedConfiguration:
    out: ManagedConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ManagedStorageType") is not None:
        import capo_sagemaker.types.managed_storage_type

        out["managed_storage_type"] = (
            capo_sagemaker.types.managed_storage_type._deserialize_aws_json_1_1(
                data["ManagedStorageType"]
            )
        )
    return out
