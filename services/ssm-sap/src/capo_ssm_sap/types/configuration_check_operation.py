"""Generated from Smithy shape ``com.amazonaws.ssmsap#ConfigurationCheckOperation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_ssm_sap.types.application_id
    import capo_ssm_sap.types.configuration_check_type
    import capo_ssm_sap.types.operation_id
    import capo_ssm_sap.types.operation_status
    import capo_ssm_sap.types.rule_status_counts


class ConfigurationCheckOperation(TypedDict, closed=True):
    id: NotRequired["capo_ssm_sap.types.operation_id.OperationId"]
    """<p>The unique identifier of the configuration check operation.</p>"""
    application_id: NotRequired["capo_ssm_sap.types.application_id.ApplicationId"]
    """<p>The ID of the application against which the configuration check was performed.</p>"""
    status: NotRequired["capo_ssm_sap.types.operation_status.OperationStatus"]
    """<p>The current status of the configuration check operation.</p>"""
    status_message: NotRequired["str"]
    """<p>A message providing additional details about the status of the configuration check operation.</p>"""
    configuration_check_id: NotRequired[
        "capo_ssm_sap.types.configuration_check_type.ConfigurationCheckType"
    ]
    """<p>The unique identifier of the configuration check that was performed.</p>"""
    configuration_check_name: NotRequired["str"]
    """<p>The name of the configuration check that was performed.</p>"""
    configuration_check_description: NotRequired["str"]
    """<p>A description of the configuration check that was performed.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The time at which the configuration check operation started.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>The time at which the configuration check operation completed.</p>"""
    rule_status_counts: NotRequired[
        "capo_ssm_sap.types.rule_status_counts.RuleStatusCounts"
    ]
    """<p>A summary of all the rule results, showing counts for each status type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigurationCheckOperation:
    out: ConfigurationCheckOperation = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("Status") is not None:
        import capo_ssm_sap.types.operation_status

        out["status"] = capo_ssm_sap.types.operation_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("ConfigurationCheckId") is not None:
        import capo_ssm_sap.types.configuration_check_type

        out["configuration_check_id"] = (
            capo_ssm_sap.types.configuration_check_type._deserialize_json(
                data["ConfigurationCheckId"]
            )
        )
    if data.get("ConfigurationCheckName") is not None:
        out["configuration_check_name"] = data["ConfigurationCheckName"]
    if data.get("ConfigurationCheckDescription") is not None:
        out["configuration_check_description"] = data["ConfigurationCheckDescription"]
    if data.get("StartTime") is not None:
        import capo_ssm_sap.types._prelude.timestamp

        out["start_time"] = capo_ssm_sap.types._prelude.timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_ssm_sap.types._prelude.timestamp

        out["end_time"] = capo_ssm_sap.types._prelude.timestamp._deserialize_json(
            data["EndTime"]
        )
    if data.get("RuleStatusCounts") is not None:
        import capo_ssm_sap.types.rule_status_counts

        out["rule_status_counts"] = (
            capo_ssm_sap.types.rule_status_counts._deserialize_json(
                data["RuleStatusCounts"]
            )
        )
    return out
