"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_category
    import capo_connect.types.analytics_widget_description
    import capo_connect.types.analytics_widget_id
    import capo_connect.types.analytics_widget_metric_configuration
    import capo_connect.types.analytics_widget_name
    import capo_connect.types.analytics_widget_presentation
    import capo_connect.types.analytics_widget_status
    import capo_connect.types.analytics_widget_template_type
    import capo_connect.types.analytics_widget_template_version
    import capo_connect.types.analytics_widget_type
    import capo_connect.types.arn
    import capo_connect.types.created_by_info
    import capo_connect.types.region_name
    import capo_connect.types.tag_map
    import capo_connect.types.timestamp


class AnalyticsWidgetDefinition(TypedDict, closed=True):
    arn: "capo_connect.types.arn.ARN"
    """<p>The Amazon Resource Name (ARN) of the widget.</p>"""
    id: "capo_connect.types.analytics_widget_id.AnalyticsWidgetId"
    """<p>The identifier of the widget.</p>"""
    name: "capo_connect.types.analytics_widget_name.AnalyticsWidgetName"
    """<p>The name of the widget.</p>"""
    description: NotRequired[
        "capo_connect.types.analytics_widget_description.AnalyticsWidgetDescription"
    ]
    """<p>The description of the widget.</p>"""
    status: "capo_connect.types.analytics_widget_status.AnalyticsWidgetStatus"
    """<p>The status of the widget. Valid values: <code>PUBLISHED</code> | <code>SAVED</code>.</p>"""
    type: "capo_connect.types.analytics_widget_type.AnalyticsWidgetType"
    """<p>The type of the widget. Valid values: <code>CUSTOMER_MANAGED</code> | <code>AWS_MANAGED</code>.</p>"""
    category: NotRequired[
        "capo_connect.types.analytics_widget_category.AnalyticsWidgetCategory"
    ]
    """<p>The category of the widget.</p>"""
    presentation: (
        "capo_connect.types.analytics_widget_presentation.AnalyticsWidgetPresentation"
    )
    """<p>The presentation of the widget, as a JSON string.</p> <ul> <li> <p> <code>Type</code>: The presentation type for the widget. Valid values are: <code>SUMMARY_ROW</code> | <code>TABLE</code> | <code>CHART</code>.</p> <p>Required: Yes</p> </li> <li> <p> <code>ColSpan</code>: The column span of the widget.</p> <p>Valid Range: Minimum value of 1. Maximum value of 6.</p> <p>Required: Yes</p> </li> <li> <p> <code>RowSpan</code>: The row span of the widget.</p> <p>Valid Range: Minimum value of 1. Maximum value of 100.</p> <p>Required: Yes</p> </li> <li> <p> <code>PageSize</code>: The page size of the widget, for a <code>TABLE</code> or <code>CHART</code> type.</p> <p>Valid Range: Minimum value of 1. Maximum value of 200.</p> <p>Required: No</p> </li> <li> <p> <code>Layout</code>: The layout for the widget. It applies to type <code>CHART</code>. Valid values are: <code>VERTICAL</code> | <code>HORIZONTAL</code>. It defaults to <code>VERTICAL</code>.</p> <p>Required: No</p> </li> <li> <p> <code>StackingProperties</code>: The stacking properties for the widget, which enables series stacking. It applies to type <code>CHART</code>. It includes the following:</p> <ul> <li> <p> <code>Id</code>: The identifier of the second grouping set to enable stacking on.</p> </li> </ul> <p>Required: No</p> </li> <li> <p> <code>Mark</code>: The mark applied to all data for the widget. It applies to type <code>CHART</code>. Valid values are: <code>BAR</code> | <code>LINE</code>.</p> <p>Required: No</p> </li> <li> <p> <code>ExpandAll</code>: The display setting for rows to be all expanded, for a <code>TABLE</code> type. Valid values are: <code>true</code> | <code>false</code>. It defaults to <code>false</code>.</p> <p>Required: No</p> </li> <li> <p> <code>Annotations</code>: The annotations for the widget. It applies to type <code>CHART</code>. It includes the following:</p> <ul> <li> <p> <code>Mark</code>: The mark for the annotation. Valid values are: <code>LINE</code>.</p> <p>Required: Yes</p> </li> <li> <p> <code>AnnotationType</code>: The type for the annotation. Valid values are:</p> <ul> <li> <p> <code>LAST_UPDATE</code>: The most recent metric update. Useful for intraday timeseries charts.</p> </li> </ul> <p>Required: Yes</p> </li> <li> <p> <code>Points</code>: The points for the annotation. It includes the following:</p> <ul> <li> <p> <code>X</code>: The point on the x-axis. Can be set to <code>{now}</code> for when <code>LAST_UPDATE</code> is set for the type.</p> </li> </ul> <p>Required: Yes</p> </li> </ul> <p>Required: No</p> </li> </ul>"""
    metric_configuration: "capo_connect.types.analytics_widget_metric_configuration.AnalyticsWidgetMetricConfiguration"
    """<p>The metric configuration of the widget.</p>"""
    created_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp of when the widget was created.</p>"""
    created_user: NotRequired["capo_connect.types.created_by_info.CreatedByInfo"]
    """<p>The user or identity that created the widget.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Region where the widget was last modified.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp of when the widget was last modified.</p>"""
    last_modified_user: NotRequired["capo_connect.types.created_by_info.CreatedByInfo"]
    """<p>The user or identity that last modified the widget.</p>"""
    template_type: NotRequired[
        "capo_connect.types.analytics_widget_template_type.AnalyticsWidgetTemplateType"
    ]
    """<p>The template type that the widget was created from. This is mostly relevant for Amazon Web Services managed widget templates.</p>"""
    template_version: NotRequired[
        "capo_connect.types.analytics_widget_template_version.AnalyticsWidgetTemplateVersion"
    ]
    """<p>The template version that the widget was created from. This is mostly relevant for Amazon Web Services managed widget templates.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsWidgetDefinition) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_connect.types.analytics_widget_status

    out["Status"] = capo_connect.types.analytics_widget_status.serialize_json(
        value["status"]
    )
    import capo_connect.types.analytics_widget_type

    out["Type"] = capo_connect.types.analytics_widget_type.serialize_json(value["type"])
    if "category" in value:
        out["Category"] = value["category"]
    out["Presentation"] = value["presentation"]
    import capo_connect.types.analytics_widget_metric_configuration

    out["MetricConfiguration"] = (
        capo_connect.types.analytics_widget_metric_configuration.serialize_json(
            value["metric_configuration"]
        )
    )
    if "created_time" in value:
        import capo_connect.types.timestamp

        out["CreatedTime"] = capo_connect.types.timestamp.serialize_json(
            value["created_time"]
        )
    if "created_user" in value:
        import capo_connect.types.created_by_info

        out["CreatedUser"] = capo_connect.types.created_by_info.serialize_json(
            value["created_user"]
        )
    if "last_modified_region" in value:
        out["LastModifiedRegion"] = value["last_modified_region"]
    if "last_modified_time" in value:
        import capo_connect.types.timestamp

        out["LastModifiedTime"] = capo_connect.types.timestamp.serialize_json(
            value["last_modified_time"]
        )
    if "last_modified_user" in value:
        import capo_connect.types.created_by_info

        out["LastModifiedUser"] = capo_connect.types.created_by_info.serialize_json(
            value["last_modified_user"]
        )
    if "template_type" in value:
        out["TemplateType"] = value["template_type"]
    if "template_version" in value:
        out["TemplateVersion"] = value["template_version"]
    if "tags" in value:
        import capo_connect.types.tag_map

        out["Tags"] = capo_connect.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> AnalyticsWidgetDefinition:
    out: AnalyticsWidgetDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_connect.types.analytics_widget_status

        out["status"] = capo_connect.types.analytics_widget_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_connect.types.analytics_widget_status.AnalyticsWidgetStatus", ""
        )
    if data.get("Type") is not None:
        import capo_connect.types.analytics_widget_type

        out["type"] = capo_connect.types.analytics_widget_type.deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_connect.types.analytics_widget_type.AnalyticsWidgetType", ""
        )
    if data.get("Category") is not None:
        out["category"] = data["Category"]
    if data.get("Presentation") is not None:
        out["presentation"] = data["Presentation"]
    else:
        out["presentation"] = ""
    if data.get("MetricConfiguration") is not None:
        import capo_connect.types.analytics_widget_metric_configuration

        out["metric_configuration"] = (
            capo_connect.types.analytics_widget_metric_configuration.deserialize_json(
                data["MetricConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "AnalyticsWidgetDefinition.metric_configuration required"
        )
    if data.get("CreatedTime") is not None:
        import capo_connect.types.timestamp

        out["created_time"] = capo_connect.types.timestamp.deserialize_json(
            data["CreatedTime"]
        )
    if data.get("CreatedUser") is not None:
        import capo_connect.types.created_by_info

        out["created_user"] = capo_connect.types.created_by_info.deserialize_json(
            data["CreatedUser"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp.deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedUser") is not None:
        import capo_connect.types.created_by_info

        out["last_modified_user"] = capo_connect.types.created_by_info.deserialize_json(
            data["LastModifiedUser"]
        )
    if data.get("TemplateType") is not None:
        out["template_type"] = data["TemplateType"]
    if data.get("TemplateVersion") is not None:
        out["template_version"] = data["TemplateVersion"]
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map.deserialize_json(data["Tags"])
    return out
