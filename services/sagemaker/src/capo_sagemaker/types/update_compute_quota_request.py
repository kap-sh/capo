"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateComputeQuotaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.activation_state
    import capo_sagemaker.types.compute_quota_config
    import capo_sagemaker.types.compute_quota_id
    import capo_sagemaker.types.compute_quota_target
    import capo_sagemaker.types.entity_description
    import capo_sagemaker.types.integer


class UpdateComputeQuotaRequest(TypedDict, closed=True):
    compute_quota_id: NotRequired[
        "capo_sagemaker.types.compute_quota_id.ComputeQuotaId"
    ]
    """<p>ID of the compute allocation definition.</p>"""
    target_version: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>Target version.</p>"""
    compute_quota_config: NotRequired[
        "capo_sagemaker.types.compute_quota_config.ComputeQuotaConfig"
    ]
    """<p>Configuration of the compute allocation definition. This includes the resource sharing option, and the setting to preempt low priority tasks.</p>"""
    compute_quota_target: NotRequired[
        "capo_sagemaker.types.compute_quota_target.ComputeQuotaTarget"
    ]
    """<p>The target entity to allocate compute resources to.</p>"""
    activation_state: NotRequired[
        "capo_sagemaker.types.activation_state.ActivationState"
    ]
    """<p>The state of the compute allocation being described. Use to enable or disable compute allocation.</p> <p>Default is <code>Enabled</code>.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.entity_description.EntityDescription"
    ]
    """<p>Description of the compute allocation definition.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateComputeQuotaRequest) -> dict:
    out: dict = {}
    if "compute_quota_id" in value:
        out["ComputeQuotaId"] = value["compute_quota_id"]
    if "target_version" in value:
        out["TargetVersion"] = value["target_version"]
    if "compute_quota_config" in value:
        import capo_sagemaker.types.compute_quota_config

        out["ComputeQuotaConfig"] = (
            capo_sagemaker.types.compute_quota_config._serialize_aws_json_1_1(
                value["compute_quota_config"]
            )
        )
    if "compute_quota_target" in value:
        import capo_sagemaker.types.compute_quota_target

        out["ComputeQuotaTarget"] = (
            capo_sagemaker.types.compute_quota_target._serialize_aws_json_1_1(
                value["compute_quota_target"]
            )
        )
    if "activation_state" in value:
        import capo_sagemaker.types.activation_state

        out["ActivationState"] = (
            capo_sagemaker.types.activation_state._serialize_aws_json_1_1(
                value["activation_state"]
            )
        )
    if "description" in value:
        out["Description"] = value["description"]
    return out
