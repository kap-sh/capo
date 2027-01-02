"""Generated from Smithy shape ``com.amazonaws.quicksight#DashboardVersion``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.dashboard_error_list
    import capo_quicksight.types.data_set_arns_list
    import capo_quicksight.types.resource_status
    import capo_quicksight.types.sheet_list
    import capo_quicksight.types.timestamp
    import capo_quicksight.types.topic_arns_list
    import capo_quicksight.types.version_description
    import capo_quicksight.types.version_number


class DashboardVersion(TypedDict, closed=True):
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that this dashboard version was created.</p>"""
    errors: NotRequired["capo_quicksight.types.dashboard_error_list.DashboardErrorList"]
    """<p>Errors associated with this dashboard version.</p>"""
    version_number: NotRequired["capo_quicksight.types.version_number.VersionNumber"]
    """<p>Version number for this version of the dashboard.</p>"""
    status: NotRequired["capo_quicksight.types.resource_status.ResourceStatus"]
    """<p>The HTTP status of the request.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    source_entity_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>Source entity ARN.</p>"""
    data_set_arns: NotRequired[
        "capo_quicksight.types.data_set_arns_list.DataSetArnsList"
    ]
    """<p>The Amazon Resource Names (ARNs) for the datasets that are associated with this version of the dashboard.</p>"""
    topic_arns: NotRequired["capo_quicksight.types.topic_arns_list.TopicArnsList"]
    """<p>The Amazon Resource Names (ARNs) for the topics that are associated with this version of the dashboard.</p>"""
    description: NotRequired[
        "capo_quicksight.types.version_description.VersionDescription"
    ]
    """<p>Description.</p>"""
    theme_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN of the theme associated with a version of the dashboard.</p>"""
    sheets: NotRequired["capo_quicksight.types.sheet_list.SheetList"]
    """<p>A list of the associated sheets with the unique identifier and name of each sheet.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DashboardVersion:
    out: DashboardVersion = {}  # type: ignore[typeddict-item]
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["created_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("Errors") is not None:
        import capo_quicksight.types.dashboard_error_list

        out["errors"] = capo_quicksight.types.dashboard_error_list._deserialize_json(
            data["Errors"]
        )
    if data.get("VersionNumber") is not None:
        out["version_number"] = data["VersionNumber"]
    if data.get("Status") is not None:
        import capo_quicksight.types.resource_status

        out["status"] = capo_quicksight.types.resource_status._deserialize_json(
            data["Status"]
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("SourceEntityArn") is not None:
        out["source_entity_arn"] = data["SourceEntityArn"]
    if data.get("DataSetArns") is not None:
        import capo_quicksight.types.data_set_arns_list

        out["data_set_arns"] = (
            capo_quicksight.types.data_set_arns_list._deserialize_json(
                data["DataSetArns"]
            )
        )
    if data.get("TopicArns") is not None:
        import capo_quicksight.types.topic_arns_list

        out["topic_arns"] = capo_quicksight.types.topic_arns_list._deserialize_json(
            data["TopicArns"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ThemeArn") is not None:
        out["theme_arn"] = data["ThemeArn"]
    if data.get("Sheets") is not None:
        import capo_quicksight.types.sheet_list

        out["sheets"] = capo_quicksight.types.sheet_list._deserialize_json(
            data["Sheets"]
        )
    return out


def _redact_sensitive(value: DashboardVersion) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sheets" in value:
        import capo_quicksight.types.sheet_list

        out["sheets"] = capo_quicksight.types.sheet_list._redact_sensitive(
            value["sheets"]
        )
    return out
