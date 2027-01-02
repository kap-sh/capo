"""Generated from Smithy shape ``com.amazonaws.pinpoint#SegmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__integer
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.map_of__string
    import capo_pinpoint.types.segment_dimensions
    import capo_pinpoint.types.segment_group_list
    import capo_pinpoint.types.segment_import_resource
    import capo_pinpoint.types.segment_type


class SegmentResponse(TypedDict, closed=True):
    application_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the application that the segment is associated with.</p>"""
    arn: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the segment.</p>"""
    creation_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date and time when the segment was created.</p>"""
    dimensions: NotRequired["capo_pinpoint.types.segment_dimensions.SegmentDimensions"]
    """<p>The dimension settings for the segment.</p>"""
    id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the segment.</p>"""
    import_definition: NotRequired[
        "capo_pinpoint.types.segment_import_resource.SegmentImportResource"
    ]
    """<p>The settings for the import job that's associated with the segment.</p>"""
    last_modified_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date and time when the segment was last modified.</p>"""
    name: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The name of the segment.</p>"""
    segment_groups: NotRequired[
        "capo_pinpoint.types.segment_group_list.SegmentGroupList"
    ]
    """<p>A list of one or more segment groups that apply to the segment. Each segment group consists of zero or more base segments and the dimensions that are applied to those base segments.</p>"""
    segment_type: NotRequired["capo_pinpoint.types.segment_type.SegmentType"]
    """<p>The segment type. Valid values are:</p> <ul><li><p>DIMENSIONAL - A dynamic segment, which is a segment that uses selection criteria that you specify and is based on endpoint data that's reported by your app. Dynamic segments can change over time.</p></li> <li><p>IMPORT - A static segment, which is a segment that uses selection criteria that you specify and is based on endpoint definitions that you import from a file. Imported segments are static; they don't change over time.</p></li></ul>"""
    tags: NotRequired["capo_pinpoint.types.map_of__string.MapOf__string"]
    """<p>A string-to-string map of key-value pairs that identifies the tags that are associated with the segment. Each tag consists of a required tag key and an associated tag value.</p>"""
    version: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The version number of the segment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SegmentResponse:
    out: SegmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreationDate") is not None:
        out["creation_date"] = data["CreationDate"]
    if data.get("Dimensions") is not None:
        import capo_pinpoint.types.segment_dimensions

        out["dimensions"] = capo_pinpoint.types.segment_dimensions._deserialize_json(
            data["Dimensions"]
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ImportDefinition") is not None:
        import capo_pinpoint.types.segment_import_resource

        out["import_definition"] = (
            capo_pinpoint.types.segment_import_resource._deserialize_json(
                data["ImportDefinition"]
            )
        )
    if data.get("LastModifiedDate") is not None:
        out["last_modified_date"] = data["LastModifiedDate"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("SegmentGroups") is not None:
        import capo_pinpoint.types.segment_group_list

        out["segment_groups"] = (
            capo_pinpoint.types.segment_group_list._deserialize_json(
                data["SegmentGroups"]
            )
        )
    if data.get("SegmentType") is not None:
        import capo_pinpoint.types.segment_type

        out["segment_type"] = capo_pinpoint.types.segment_type._deserialize_json(
            data["SegmentType"]
        )
    if data.get("tags") is not None:
        import capo_pinpoint.types.map_of__string

        out["tags"] = capo_pinpoint.types.map_of__string._deserialize_json(data["tags"])
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
