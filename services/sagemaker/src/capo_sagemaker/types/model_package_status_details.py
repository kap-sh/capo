"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelPackageStatusDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_status_item_list


class ModelPackageStatusDetails(TypedDict, closed=True):
    validation_statuses: NotRequired[
        "capo_sagemaker.types.model_package_status_item_list.ModelPackageStatusItemList"
    ]
    """<p>The validation status of the model package.</p>"""
    image_scan_statuses: NotRequired[
        "capo_sagemaker.types.model_package_status_item_list.ModelPackageStatusItemList"
    ]
    """<p>The status of the scan of the Docker image container for the model package.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelPackageStatusDetails:
    out: ModelPackageStatusDetails = {}  # type: ignore[typeddict-item]
    if data.get("ValidationStatuses") is not None:
        import capo_sagemaker.types.model_package_status_item_list

        out["validation_statuses"] = (
            capo_sagemaker.types.model_package_status_item_list._deserialize_aws_json_1_1(
                data["ValidationStatuses"]
            )
        )
    if data.get("ImageScanStatuses") is not None:
        import capo_sagemaker.types.model_package_status_item_list

        out["image_scan_statuses"] = (
            capo_sagemaker.types.model_package_status_item_list._deserialize_aws_json_1_1(
                data["ImageScanStatuses"]
            )
        )
    return out
