"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListFailuresForLicenseConfigurationOperationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.license_operation_failure_list
    import capo_license_manager.types.string


class ListFailuresForLicenseConfigurationOperationsResponse(TypedDict, closed=True):
    license_operation_failure_list: NotRequired[
        "capo_license_manager.types.license_operation_failure_list.LicenseOperationFailureList"
    ]
    """<p>License configuration operations that failed.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListFailuresForLicenseConfigurationOperationsResponse:
    out: ListFailuresForLicenseConfigurationOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseOperationFailureList") is not None:
        import capo_license_manager.types.license_operation_failure_list

        out["license_operation_failure_list"] = (
            capo_license_manager.types.license_operation_failure_list._deserialize_aws_json_1_1(
                data["LicenseOperationFailureList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
