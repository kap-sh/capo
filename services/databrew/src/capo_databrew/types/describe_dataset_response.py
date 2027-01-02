"""Generated from Smithy shape ``com.amazonaws.databrew#DescribeDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_databrew.errors import DeserializationError

if TYPE_CHECKING:
    import capo_databrew.types.arn
    import capo_databrew.types.created_by
    import capo_databrew.types.dataset_name
    import capo_databrew.types.date
    import capo_databrew.types.format_options
    import capo_databrew.types.input
    import capo_databrew.types.input_format
    import capo_databrew.types.last_modified_by
    import capo_databrew.types.path_options
    import capo_databrew.types.source
    import capo_databrew.types.tag_map


class DescribeDatasetResponse(TypedDict, closed=True):
    created_by: NotRequired["capo_databrew.types.created_by.CreatedBy"]
    """<p>The identifier (user name) of the user who created the dataset.</p>"""
    create_date: NotRequired["capo_databrew.types.date.Date"]
    """<p>The date and time that the dataset was created.</p>"""
    name: "capo_databrew.types.dataset_name.DatasetName"
    """<p>The name of the dataset.</p>"""
    format: NotRequired["capo_databrew.types.input_format.InputFormat"]
    """<p>The file format of a dataset that is created from an Amazon S3 file or folder.</p>"""
    format_options: NotRequired["capo_databrew.types.format_options.FormatOptions"]
    input: "capo_databrew.types.input.Input"
    last_modified_date: NotRequired["capo_databrew.types.date.Date"]
    """<p>The date and time that the dataset was last modified.</p>"""
    last_modified_by: NotRequired["capo_databrew.types.last_modified_by.LastModifiedBy"]
    """<p>The identifier (user name) of the user who last modified the dataset.</p>"""
    source: NotRequired["capo_databrew.types.source.Source"]
    """<p>The location of the data for this dataset, Amazon S3 or the Glue Data Catalog.</p>"""
    path_options: NotRequired["capo_databrew.types.path_options.PathOptions"]
    """<p>A set of options that defines how DataBrew interprets an Amazon S3 path of the dataset.</p>"""
    tags: NotRequired["capo_databrew.types.tag_map.TagMap"]
    """<p>Metadata tags associated with this dataset.</p>"""
    resource_arn: NotRequired["capo_databrew.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDatasetResponse:
    out: DescribeDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("CreatedBy") is not None:
        out["created_by"] = data["CreatedBy"]
    if data.get("CreateDate") is not None:
        import capo_databrew.types.date

        out["create_date"] = capo_databrew.types.date._deserialize_json(
            data["CreateDate"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Format") is not None:
        import capo_databrew.types.input_format

        out["format"] = capo_databrew.types.input_format._deserialize_json(
            data["Format"]
        )
    if data.get("FormatOptions") is not None:
        import capo_databrew.types.format_options

        out["format_options"] = capo_databrew.types.format_options._deserialize_json(
            data["FormatOptions"]
        )
    if data.get("Input") is not None:
        import capo_databrew.types.input

        out["input"] = capo_databrew.types.input._deserialize_json(data["Input"])
    else:
        raise DeserializationError("DescribeDatasetResponse.input required")
    if data.get("LastModifiedDate") is not None:
        import capo_databrew.types.date

        out["last_modified_date"] = capo_databrew.types.date._deserialize_json(
            data["LastModifiedDate"]
        )
    if data.get("LastModifiedBy") is not None:
        out["last_modified_by"] = data["LastModifiedBy"]
    if data.get("Source") is not None:
        import capo_databrew.types.source

        out["source"] = capo_databrew.types.source._deserialize_json(data["Source"])
    if data.get("PathOptions") is not None:
        import capo_databrew.types.path_options

        out["path_options"] = capo_databrew.types.path_options._deserialize_json(
            data["PathOptions"]
        )
    if data.get("Tags") is not None:
        import capo_databrew.types.tag_map

        out["tags"] = capo_databrew.types.tag_map._deserialize_json(data["Tags"])
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    return out
