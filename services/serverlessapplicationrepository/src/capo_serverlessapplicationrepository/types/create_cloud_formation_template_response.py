"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#CreateCloudFormationTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.__string
    import capo_serverlessapplicationrepository.types.status


class CreateCloudFormationTemplateResponse(TypedDict, closed=True):
    application_id: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    """<p>The application Amazon Resource Name (ARN).</p>"""
    creation_time: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    """<p>The date and time this resource was created.</p>"""
    expiration_time: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    """<p>The date and time this template expires. Templates expire 1 hour after creation.</p>"""
    semantic_version: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    """<p>The semantic version of the application:</p><p> <a href="https://semver.org/">https://semver.org/</a> </p>"""
    status: NotRequired["capo_serverlessapplicationrepository.types.status.Status"]
    """<p>Status of the template creation workflow.</p><p>Possible values: PREPARING | ACTIVE | EXPIRED </p>"""
    template_id: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    r"""<p>The UUID returned by CreateCloudFormationTemplate.</p><p>Pattern: [0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}</p>"""
    template_url: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    """<p>A link to the template that can be used to deploy the application using AWS CloudFormation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCloudFormationTemplateResponse:
    out: CreateCloudFormationTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    if data.get("creationTime") is not None:
        out["creation_time"] = data["creationTime"]
    if data.get("expirationTime") is not None:
        out["expiration_time"] = data["expirationTime"]
    if data.get("semanticVersion") is not None:
        out["semantic_version"] = data["semanticVersion"]
    if data.get("status") is not None:
        import capo_serverlessapplicationrepository.types.status

        out["status"] = (
            capo_serverlessapplicationrepository.types.status._deserialize_json(
                data["status"]
            )
        )
    if data.get("templateId") is not None:
        out["template_id"] = data["templateId"]
    if data.get("templateUrl") is not None:
        out["template_url"] = data["templateUrl"]
    return out
