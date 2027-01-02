"""Generated from Smithy shape ``com.amazonaws.devopsagent#RegisterServiceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.additional_service_registration_step
    import capo_devops_agent.types.kms_key_arn
    import capo_devops_agent.types.service_id
    import capo_devops_agent.types.tags


class RegisterServiceOutput(TypedDict, closed=True):
    service_id: NotRequired["capo_devops_agent.types.service_id.ServiceId"]
    """<p>Service ID - present when registration is complete, absent when additional steps are required</p>"""
    additional_step: NotRequired[
        "capo_devops_agent.types.additional_service_registration_step.AdditionalServiceRegistrationStep"
    ]
    """<p>Indicates if additional steps are required to complete service registration (e.g., 3-legged OAuth)</p>"""
    kms_key_arn: NotRequired["capo_devops_agent.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of the AWS Key Management Service (AWS KMS) customer managed key that's used to encrypt resources.</p>"""
    tags: NotRequired["capo_devops_agent.types.tags.Tags"]
    """<p>Tags associated with the registered Service.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterServiceOutput:
    out: RegisterServiceOutput = {}  # type: ignore[typeddict-item]
    if data.get("serviceId") is not None:
        out["service_id"] = data["serviceId"]
    if data.get("additionalStep") is not None:
        import capo_devops_agent.types.additional_service_registration_step

        out["additional_step"] = (
            capo_devops_agent.types.additional_service_registration_step._deserialize_json(
                data["additionalStep"]
            )
        )
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("tags") is not None:
        import capo_devops_agent.types.tags

        out["tags"] = capo_devops_agent.types.tags._deserialize_json(data["tags"])
    return out
