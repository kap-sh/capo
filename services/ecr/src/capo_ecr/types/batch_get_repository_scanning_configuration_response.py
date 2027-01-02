"""Generated from Smithy shape ``com.amazonaws.ecr#BatchGetRepositoryScanningConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.repository_scanning_configuration_failure_list
    import capo_ecr.types.repository_scanning_configuration_list


class BatchGetRepositoryScanningConfigurationResponse(TypedDict, closed=True):
    scanning_configurations: NotRequired[
        "capo_ecr.types.repository_scanning_configuration_list.RepositoryScanningConfigurationList"
    ]
    """<p>The scanning configuration for the requested repositories.</p>"""
    failures: NotRequired[
        "capo_ecr.types.repository_scanning_configuration_failure_list.RepositoryScanningConfigurationFailureList"
    ]
    """<p>Any failures associated with the call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> BatchGetRepositoryScanningConfigurationResponse:
    out: BatchGetRepositoryScanningConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("scanningConfigurations") is not None:
        import capo_ecr.types.repository_scanning_configuration_list

        out["scanning_configurations"] = (
            capo_ecr.types.repository_scanning_configuration_list._deserialize_aws_json_1_1(
                data["scanningConfigurations"]
            )
        )
    if data.get("failures") is not None:
        import capo_ecr.types.repository_scanning_configuration_failure_list

        out["failures"] = (
            capo_ecr.types.repository_scanning_configuration_failure_list._deserialize_aws_json_1_1(
                data["failures"]
            )
        )
    return out
