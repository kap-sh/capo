"""Generated from Smithy shape ``com.amazonaws.quicksight#TemplateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.template_name
    import capo_quicksight.types.timestamp
    import capo_quicksight.types.version_number


class TemplateSummary(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>A summary of a template.</p>"""
    template_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the template. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    name: NotRequired["capo_quicksight.types.template_name.TemplateName"]
    """<p>A display name for the template.</p>"""
    latest_version_number: NotRequired[
        "capo_quicksight.types.version_number.VersionNumber"
    ]
    """<p>A structure containing a list of version numbers for the template summary.</p>"""
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The last time that this template was created.</p>"""
    last_updated_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The last time that this template was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TemplateSummary:
    out: TemplateSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("TemplateId") is not None:
        out["template_id"] = data["TemplateId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("LatestVersionNumber") is not None:
        out["latest_version_number"] = data["LatestVersionNumber"]
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["created_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["last_updated_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["LastUpdatedTime"]
        )
    return out
