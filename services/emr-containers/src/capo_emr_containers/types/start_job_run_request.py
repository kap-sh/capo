"""Generated from Smithy shape ``com.amazonaws.emrcontainers#StartJobRunRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.client_token
    import capo_emr_containers.types.configuration_overrides
    import capo_emr_containers.types.iam_role_arn
    import capo_emr_containers.types.job_driver
    import capo_emr_containers.types.release_label
    import capo_emr_containers.types.resource_id_string
    import capo_emr_containers.types.resource_name_string
    import capo_emr_containers.types.retry_policy_configuration
    import capo_emr_containers.types.tag_map
    import capo_emr_containers.types.template_parameter_input_map


class StartJobRunRequest(TypedDict, closed=True):
    name: NotRequired[
        "capo_emr_containers.types.resource_name_string.ResourceNameString"
    ]
    """<p>The name of the job run.</p>"""
    virtual_cluster_id: "capo_emr_containers.types.resource_id_string.ResourceIdString"
    """<p>The virtual cluster ID for which the job run request is submitted.</p>"""
    client_token: "capo_emr_containers.types.client_token.ClientToken"
    """<p>The client idempotency token of the job run request. </p>"""
    execution_role_arn: NotRequired["capo_emr_containers.types.iam_role_arn.IAMRoleArn"]
    """<p>The execution role ARN for the job run.</p>"""
    release_label: NotRequired["capo_emr_containers.types.release_label.ReleaseLabel"]
    """<p>The Amazon EMR release version to use for the job run.</p>"""
    job_driver: NotRequired["capo_emr_containers.types.job_driver.JobDriver"]
    """<p>The job driver for the job run.</p>"""
    configuration_overrides: NotRequired[
        "capo_emr_containers.types.configuration_overrides.ConfigurationOverrides"
    ]
    """<p>The configuration overrides for the job run.</p>"""
    tags: NotRequired["capo_emr_containers.types.tag_map.TagMap"]
    """<p>The tags assigned to job runs.</p>"""
    job_template_id: NotRequired[
        "capo_emr_containers.types.resource_id_string.ResourceIdString"
    ]
    """<p>The job template ID to be used to start the job run.</p>"""
    job_template_parameters: NotRequired[
        "capo_emr_containers.types.template_parameter_input_map.TemplateParameterInputMap"
    ]
    """<p>The values of job template parameters to start a job run.</p>"""
    retry_policy_configuration: NotRequired[
        "capo_emr_containers.types.retry_policy_configuration.RetryPolicyConfiguration"
    ]
    """<p>The retry policy configuration for the job run.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartJobRunRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    out["clientToken"] = value["client_token"]
    if "execution_role_arn" in value:
        out["executionRoleArn"] = value["execution_role_arn"]
    if "release_label" in value:
        out["releaseLabel"] = value["release_label"]
    if "job_driver" in value:
        import capo_emr_containers.types.job_driver

        out["jobDriver"] = capo_emr_containers.types.job_driver._serialize_json(
            value["job_driver"]
        )
    if "configuration_overrides" in value:
        import capo_emr_containers.types.configuration_overrides

        out["configurationOverrides"] = (
            capo_emr_containers.types.configuration_overrides._serialize_json(
                value["configuration_overrides"]
            )
        )
    if "tags" in value:
        import capo_emr_containers.types.tag_map

        out["tags"] = capo_emr_containers.types.tag_map._serialize_json(value["tags"])
    if "job_template_id" in value:
        out["jobTemplateId"] = value["job_template_id"]
    if "job_template_parameters" in value:
        import capo_emr_containers.types.template_parameter_input_map

        out["jobTemplateParameters"] = (
            capo_emr_containers.types.template_parameter_input_map._serialize_json(
                value["job_template_parameters"]
            )
        )
    if "retry_policy_configuration" in value:
        import capo_emr_containers.types.retry_policy_configuration

        out["retryPolicyConfiguration"] = (
            capo_emr_containers.types.retry_policy_configuration._serialize_json(
                value["retry_policy_configuration"]
            )
        )
    return out


def _redact_sensitive(value: StartJobRunRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "job_driver" in value:
        import capo_emr_containers.types.job_driver

        out["job_driver"] = capo_emr_containers.types.job_driver._redact_sensitive(
            value["job_driver"]
        )
    if "configuration_overrides" in value:
        import capo_emr_containers.types.configuration_overrides

        out["configuration_overrides"] = (
            capo_emr_containers.types.configuration_overrides._redact_sensitive(
                value["configuration_overrides"]
            )
        )
    return out
