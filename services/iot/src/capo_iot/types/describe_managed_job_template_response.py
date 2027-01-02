"""Generated from Smithy shape ``com.amazonaws.iot#DescribeManagedJobTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.document_parameters
    import capo_iot.types.environments
    import capo_iot.types.job_description
    import capo_iot.types.job_document
    import capo_iot.types.job_template_arn
    import capo_iot.types.managed_job_template_name
    import capo_iot.types.managed_template_version


class DescribeManagedJobTemplateResponse(TypedDict, closed=True):
    template_name: NotRequired[
        "capo_iot.types.managed_job_template_name.ManagedJobTemplateName"
    ]
    """<p>The unique name of a managed template, such as <code>AWS-Reboot</code>.</p>"""
    template_arn: NotRequired["capo_iot.types.job_template_arn.JobTemplateArn"]
    """<p>The unique Amazon Resource Name (ARN) of the managed template.</p>"""
    description: NotRequired["capo_iot.types.job_description.JobDescription"]
    """<p>The unique description of a managed template.</p>"""
    template_version: NotRequired[
        "capo_iot.types.managed_template_version.ManagedTemplateVersion"
    ]
    """<p>The version for a managed template.</p>"""
    environments: NotRequired["capo_iot.types.environments.Environments"]
    """<p>A list of environments that are supported with the managed job template.</p>"""
    document_parameters: NotRequired[
        "capo_iot.types.document_parameters.DocumentParameters"
    ]
    """<p>A map of key-value pairs that you can use as guidance to specify the inputs for creating a job from a managed template.</p> <note> <p> <code>documentParameters</code> can only be used when creating jobs from Amazon Web Services managed templates. This parameter can't be used with custom job templates or to create jobs from them.</p> </note>"""
    document: NotRequired["capo_iot.types.job_document.JobDocument"]
    """<p>The document schema for a managed job template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeManagedJobTemplateResponse:
    out: DescribeManagedJobTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("templateName") is not None:
        out["template_name"] = data["templateName"]
    if data.get("templateArn") is not None:
        out["template_arn"] = data["templateArn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("templateVersion") is not None:
        out["template_version"] = data["templateVersion"]
    if data.get("environments") is not None:
        import capo_iot.types.environments

        out["environments"] = capo_iot.types.environments._deserialize_json(
            data["environments"]
        )
    if data.get("documentParameters") is not None:
        import capo_iot.types.document_parameters

        out["document_parameters"] = (
            capo_iot.types.document_parameters._deserialize_json(
                data["documentParameters"]
            )
        )
    if data.get("document") is not None:
        out["document"] = data["document"]
    return out
