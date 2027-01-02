"""Generated from Smithy shape ``com.amazonaws.evs#EnvironmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_evs.types.arn
    import capo_evs.types.check_result
    import capo_evs.types.environment_id
    import capo_evs.types.environment_name
    import capo_evs.types.environment_state
    import capo_evs.types.vcf_version


class EnvironmentSummary(TypedDict, closed=True):
    environment_id: NotRequired["capo_evs.types.environment_id.EnvironmentId"]
    """<p>A unique ID for the environment.</p>"""
    environment_name: NotRequired["capo_evs.types.environment_name.EnvironmentName"]
    """<p> The name of the environment.</p>"""
    vcf_version: NotRequired["capo_evs.types.vcf_version.VcfVersion"]
    """<p>The VCF version of the environment.</p>"""
    environment_status: NotRequired["capo_evs.types.check_result.CheckResult"]
    """<p>Reports impaired functionality that stems from issues internal to the environment, such as impaired reachability.</p>"""
    environment_state: NotRequired["capo_evs.types.environment_state.EnvironmentState"]
    """<p>The state of an environment.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p> The date and time that the environment was created.</p>"""
    modified_at: NotRequired["datetime.datetime"]
    """<p> The date and time that the environment was modified.</p>"""
    environment_arn: NotRequired["capo_evs.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) that is associated with the environment.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EnvironmentSummary:
    out: EnvironmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    if data.get("environmentName") is not None:
        out["environment_name"] = data["environmentName"]
    if data.get("vcfVersion") is not None:
        import capo_evs.types.vcf_version

        out["vcf_version"] = capo_evs.types.vcf_version._deserialize_aws_json_1_0(
            data["vcfVersion"]
        )
    if data.get("environmentStatus") is not None:
        import capo_evs.types.check_result

        out["environment_status"] = (
            capo_evs.types.check_result._deserialize_aws_json_1_0(
                data["environmentStatus"]
            )
        )
    if data.get("environmentState") is not None:
        import capo_evs.types.environment_state

        out["environment_state"] = (
            capo_evs.types.environment_state._deserialize_aws_json_1_0(
                data["environmentState"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_evs.types._prelude.timestamp

        out["created_at"] = capo_evs.types._prelude.timestamp._deserialize_aws_json_1_0(
            data["createdAt"]
        )
    if data.get("modifiedAt") is not None:
        import capo_evs.types._prelude.timestamp

        out["modified_at"] = (
            capo_evs.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["modifiedAt"]
            )
        )
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    return out
