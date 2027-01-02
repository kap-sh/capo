"""Generated from Smithy shape ``com.amazonaws.databrew#CreateDatasetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.dataset_name
    import capo_databrew.types.format_options
    import capo_databrew.types.input
    import capo_databrew.types.input_format
    import capo_databrew.types.path_options
    import capo_databrew.types.tag_map


class CreateDatasetRequest(TypedDict, closed=True):
    name: "capo_databrew.types.dataset_name.DatasetName"
    """<p>The name of the dataset to be created. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and space.</p>"""
    format: NotRequired["capo_databrew.types.input_format.InputFormat"]
    """<p>The file format of a dataset that is created from an Amazon S3 file or folder.</p>"""
    format_options: NotRequired["capo_databrew.types.format_options.FormatOptions"]
    input: "capo_databrew.types.input.Input"
    path_options: NotRequired["capo_databrew.types.path_options.PathOptions"]
    """<p>A set of options that defines how DataBrew interprets an Amazon S3 path of the dataset.</p>"""
    tags: NotRequired["capo_databrew.types.tag_map.TagMap"]
    """<p>Metadata tags to apply to this dataset.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDatasetRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "format" in value:
        import capo_databrew.types.input_format

        out["Format"] = capo_databrew.types.input_format._serialize_json(
            value["format"]
        )
    if "format_options" in value:
        import capo_databrew.types.format_options

        out["FormatOptions"] = capo_databrew.types.format_options._serialize_json(
            value["format_options"]
        )
    import capo_databrew.types.input

    out["Input"] = capo_databrew.types.input._serialize_json(value["input"])
    if "path_options" in value:
        import capo_databrew.types.path_options

        out["PathOptions"] = capo_databrew.types.path_options._serialize_json(
            value["path_options"]
        )
    if "tags" in value:
        import capo_databrew.types.tag_map

        out["Tags"] = capo_databrew.types.tag_map._serialize_json(value["tags"])
    return out
