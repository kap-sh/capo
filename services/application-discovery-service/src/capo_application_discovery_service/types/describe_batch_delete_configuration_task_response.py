"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#DescribeBatchDeleteConfigurationTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.batch_delete_configuration_task


class DescribeBatchDeleteConfigurationTaskResponse(TypedDict, closed=True):
    task: NotRequired[
        "capo_application_discovery_service.types.batch_delete_configuration_task.BatchDeleteConfigurationTask"
    ]
    """<p> The <code>BatchDeleteConfigurationTask</code> that represents the deletion task being executed. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeBatchDeleteConfigurationTaskResponse:
    out: DescribeBatchDeleteConfigurationTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("task") is not None:
        import capo_application_discovery_service.types.batch_delete_configuration_task

        out["task"] = (
            capo_application_discovery_service.types.batch_delete_configuration_task._deserialize_aws_json_1_1(
                data["task"]
            )
        )
    return out
