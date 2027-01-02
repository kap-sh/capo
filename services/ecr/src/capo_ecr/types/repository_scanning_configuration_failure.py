"""Generated from Smithy shape ``com.amazonaws.ecr#RepositoryScanningConfigurationFailure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.repository_name
    import capo_ecr.types.scanning_configuration_failure_code
    import capo_ecr.types.scanning_configuration_failure_reason


class RepositoryScanningConfigurationFailure(TypedDict, closed=True):
    repository_name: NotRequired["capo_ecr.types.repository_name.RepositoryName"]
    """<p>The name of the repository.</p>"""
    failure_code: NotRequired[
        "capo_ecr.types.scanning_configuration_failure_code.ScanningConfigurationFailureCode"
    ]
    """<p>The failure code.</p>"""
    failure_reason: NotRequired[
        "capo_ecr.types.scanning_configuration_failure_reason.ScanningConfigurationFailureReason"
    ]
    """<p>The reason for the failure.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RepositoryScanningConfigurationFailure:
    out: RepositoryScanningConfigurationFailure = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("failureCode") is not None:
        import capo_ecr.types.scanning_configuration_failure_code

        out["failure_code"] = (
            capo_ecr.types.scanning_configuration_failure_code._deserialize_aws_json_1_1(
                data["failureCode"]
            )
        )
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    return out
