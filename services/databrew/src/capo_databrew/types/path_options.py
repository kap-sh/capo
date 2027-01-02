"""Generated from Smithy shape ``com.amazonaws.databrew#PathOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.files_limit
    import capo_databrew.types.filter_expression
    import capo_databrew.types.path_parameters_map


class PathOptions(TypedDict, closed=True):
    last_modified_date_condition: NotRequired[
        "capo_databrew.types.filter_expression.FilterExpression"
    ]
    """<p>If provided, this structure defines a date range for matching Amazon S3 objects based on their LastModifiedDate attribute in Amazon S3.</p>"""
    files_limit: NotRequired["capo_databrew.types.files_limit.FilesLimit"]
    """<p>If provided, this structure imposes a limit on a number of files that should be selected.</p>"""
    parameters: NotRequired["capo_databrew.types.path_parameters_map.PathParametersMap"]
    """<p>A structure that maps names of parameters used in the Amazon S3 path of a dataset to their definitions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PathOptions) -> dict:
    out: dict = {}
    if "last_modified_date_condition" in value:
        import capo_databrew.types.filter_expression

        out["LastModifiedDateCondition"] = (
            capo_databrew.types.filter_expression._serialize_json(
                value["last_modified_date_condition"]
            )
        )
    if "files_limit" in value:
        import capo_databrew.types.files_limit

        out["FilesLimit"] = capo_databrew.types.files_limit._serialize_json(
            value["files_limit"]
        )
    if "parameters" in value:
        import capo_databrew.types.path_parameters_map

        out["Parameters"] = capo_databrew.types.path_parameters_map._serialize_json(
            value["parameters"]
        )
    return out


def _deserialize_json(data: dict) -> PathOptions:
    out: PathOptions = {}  # type: ignore[typeddict-item]
    if data.get("LastModifiedDateCondition") is not None:
        import capo_databrew.types.filter_expression

        out["last_modified_date_condition"] = (
            capo_databrew.types.filter_expression._deserialize_json(
                data["LastModifiedDateCondition"]
            )
        )
    if data.get("FilesLimit") is not None:
        import capo_databrew.types.files_limit

        out["files_limit"] = capo_databrew.types.files_limit._deserialize_json(
            data["FilesLimit"]
        )
    if data.get("Parameters") is not None:
        import capo_databrew.types.path_parameters_map

        out["parameters"] = capo_databrew.types.path_parameters_map._deserialize_json(
            data["Parameters"]
        )
    return out
