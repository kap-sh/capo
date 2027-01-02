"""Generated from Smithy shape ``com.amazonaws.inspector#Finding``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.arn
    import capo_inspector.types.asset_attributes
    import capo_inspector.types.asset_type
    import capo_inspector.types.attribute_list
    import capo_inspector.types.bool
    import capo_inspector.types.finding_id
    import capo_inspector.types.inspector_service_attributes
    import capo_inspector.types.ioc_confidence
    import capo_inspector.types.numeric_severity
    import capo_inspector.types.numeric_version
    import capo_inspector.types.service_name
    import capo_inspector.types.severity
    import capo_inspector.types.text
    import capo_inspector.types.timestamp
    import capo_inspector.types.user_attribute_list


class Finding(TypedDict, closed=True):
    arn: "capo_inspector.types.arn.Arn"
    """<p>The ARN that specifies the finding.</p>"""
    schema_version: "capo_inspector.types.numeric_version.NumericVersion"
    """<p>The schema version of this data type.</p>"""
    service: NotRequired["capo_inspector.types.service_name.ServiceName"]
    """<p>The data element is set to "Inspector".</p>"""
    service_attributes: NotRequired[
        "capo_inspector.types.inspector_service_attributes.InspectorServiceAttributes"
    ]
    """<p>This data type is used in the <a>Finding</a> data type.</p>"""
    asset_type: NotRequired["capo_inspector.types.asset_type.AssetType"]
    """<p>The type of the host from which the finding is generated.</p>"""
    asset_attributes: NotRequired[
        "capo_inspector.types.asset_attributes.AssetAttributes"
    ]
    """<p>A collection of attributes of the host from which the finding is generated.</p>"""
    id: NotRequired["capo_inspector.types.finding_id.FindingId"]
    """<p>The ID of the finding.</p>"""
    title: NotRequired["capo_inspector.types.text.Text"]
    """<p>The name of the finding.</p>"""
    description: NotRequired["capo_inspector.types.text.Text"]
    """<p>The description of the finding.</p>"""
    recommendation: NotRequired["capo_inspector.types.text.Text"]
    """<p>The recommendation for the finding.</p>"""
    severity: NotRequired["capo_inspector.types.severity.Severity"]
    """<p>The finding severity. Values can be set to High, Medium, Low, and Informational.</p>"""
    numeric_severity: "capo_inspector.types.numeric_severity.NumericSeverity"
    """<p>The numeric value of the finding severity.</p>"""
    confidence: "capo_inspector.types.ioc_confidence.IocConfidence"
    """<p>This data element is currently not used.</p>"""
    indicator_of_compromise: NotRequired["capo_inspector.types.bool.Bool"]
    """<p>This data element is currently not used.</p>"""
    attributes: "capo_inspector.types.attribute_list.AttributeList"
    """<p>The system-defined attributes for the finding.</p>"""
    user_attributes: "capo_inspector.types.user_attribute_list.UserAttributeList"
    """<p>The user-defined attributes that are assigned to the finding.</p>"""
    created_at: "capo_inspector.types.timestamp.Timestamp"
    """<p>The time when the finding was generated.</p>"""
    updated_at: "capo_inspector.types.timestamp.Timestamp"
    """<p>The time when <a>AddAttributesToFindings</a> is called.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Finding:
    out: Finding = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("schemaVersion") is not None:
        out["schema_version"] = data["schemaVersion"]
    else:
        out["schema_version"] = 0
    if data.get("service") is not None:
        out["service"] = data["service"]
    if data.get("serviceAttributes") is not None:
        import capo_inspector.types.inspector_service_attributes

        out["service_attributes"] = (
            capo_inspector.types.inspector_service_attributes._deserialize_aws_json_1_1(
                data["serviceAttributes"]
            )
        )
    if data.get("assetType") is not None:
        import capo_inspector.types.asset_type

        out["asset_type"] = capo_inspector.types.asset_type._deserialize_aws_json_1_1(
            data["assetType"]
        )
    if data.get("assetAttributes") is not None:
        import capo_inspector.types.asset_attributes

        out["asset_attributes"] = (
            capo_inspector.types.asset_attributes._deserialize_aws_json_1_1(
                data["assetAttributes"]
            )
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("recommendation") is not None:
        out["recommendation"] = data["recommendation"]
    if data.get("severity") is not None:
        import capo_inspector.types.severity

        out["severity"] = capo_inspector.types.severity._deserialize_aws_json_1_1(
            data["severity"]
        )
    if data.get("numericSeverity") is not None:
        out["numeric_severity"] = float(data["numericSeverity"])
    else:
        out["numeric_severity"] = 0
    if data.get("confidence") is not None:
        out["confidence"] = data["confidence"]
    else:
        out["confidence"] = 0
    if data.get("indicatorOfCompromise") is not None:
        out["indicator_of_compromise"] = data["indicatorOfCompromise"]
    if data.get("attributes") is not None:
        import capo_inspector.types.attribute_list

        out["attributes"] = (
            capo_inspector.types.attribute_list._deserialize_aws_json_1_1(
                data["attributes"]
            )
        )
    else:
        out["attributes"] = []
    if data.get("userAttributes") is not None:
        import capo_inspector.types.user_attribute_list

        out["user_attributes"] = (
            capo_inspector.types.user_attribute_list._deserialize_aws_json_1_1(
                data["userAttributes"]
            )
        )
    else:
        out["user_attributes"] = []
    if data.get("createdAt") is not None:
        import capo_inspector.types.timestamp

        out["created_at"] = capo_inspector.types.timestamp._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_inspector.types.timestamp

        out["updated_at"] = capo_inspector.types.timestamp._deserialize_aws_json_1_1(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
