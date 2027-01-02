"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsAthenaWorkGroupConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_athena_work_group_configuration_result_configuration_details


class AwsAthenaWorkGroupConfigurationDetails(TypedDict, closed=True):
    result_configuration: NotRequired[
        "capo_securityhub.types.aws_athena_work_group_configuration_result_configuration_details.AwsAthenaWorkGroupConfigurationResultConfigurationDetails"
    ]
    """<p> The location in Amazon S3 where query and calculation results are stored and the encryption option, if any, used for query and calculation results. These are known as client-side settings. If workgroup settings override client-side settings, then the query uses the workgroup settings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsAthenaWorkGroupConfigurationDetails) -> dict:
    out: dict = {}
    if "result_configuration" in value:
        import capo_securityhub.types.aws_athena_work_group_configuration_result_configuration_details

        out["ResultConfiguration"] = (
            capo_securityhub.types.aws_athena_work_group_configuration_result_configuration_details._serialize_json(
                value["result_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsAthenaWorkGroupConfigurationDetails:
    out: AwsAthenaWorkGroupConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("ResultConfiguration") is not None:
        import capo_securityhub.types.aws_athena_work_group_configuration_result_configuration_details

        out["result_configuration"] = (
            capo_securityhub.types.aws_athena_work_group_configuration_result_configuration_details._deserialize_json(
                data["ResultConfiguration"]
            )
        )
    return out
