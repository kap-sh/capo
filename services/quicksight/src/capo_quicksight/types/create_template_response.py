"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.resource_status
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class CreateTemplateResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN for the template.</p>"""
    version_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN for the template, including the version information of the first version.</p>"""
    template_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the template.</p>"""
    creation_status: NotRequired["capo_quicksight.types.resource_status.ResourceStatus"]
    """<p>The template creation status.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTemplateResponse:
    out: CreateTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("VersionArn") is not None:
        out["version_arn"] = data["VersionArn"]
    if data.get("TemplateId") is not None:
        out["template_id"] = data["TemplateId"]
    if data.get("CreationStatus") is not None:
        import capo_quicksight.types.resource_status

        out["creation_status"] = (
            capo_quicksight.types.resource_status._deserialize_json(
                data["CreationStatus"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
