"""Generated from Smithy shape ``com.amazonaws.firehose#DatabaseColumnList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.database_column_include_or_exclude_list


class DatabaseColumnList(TypedDict, closed=True):
    include: NotRequired[
        "capo_firehose.types.database_column_include_or_exclude_list.DatabaseColumnIncludeOrExcludeList"
    ]
    """<p> The list of column patterns in source database to be included for Firehose to read from. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    exclude: NotRequired[
        "capo_firehose.types.database_column_include_or_exclude_list.DatabaseColumnIncludeOrExcludeList"
    ]
    """<p> The list of column patterns in source database to be excluded for Firehose to read from. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DatabaseColumnList) -> dict:
    out: dict = {}
    if "include" in value:
        import capo_firehose.types.database_column_include_or_exclude_list

        out["Include"] = (
            capo_firehose.types.database_column_include_or_exclude_list._serialize_aws_json_1_1(
                value["include"]
            )
        )
    if "exclude" in value:
        import capo_firehose.types.database_column_include_or_exclude_list

        out["Exclude"] = (
            capo_firehose.types.database_column_include_or_exclude_list._serialize_aws_json_1_1(
                value["exclude"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> DatabaseColumnList:
    out: DatabaseColumnList = {}  # type: ignore[typeddict-item]
    if data.get("Include") is not None:
        import capo_firehose.types.database_column_include_or_exclude_list

        out["include"] = (
            capo_firehose.types.database_column_include_or_exclude_list._deserialize_aws_json_1_1(
                data["Include"]
            )
        )
    if data.get("Exclude") is not None:
        import capo_firehose.types.database_column_include_or_exclude_list

        out["exclude"] = (
            capo_firehose.types.database_column_include_or_exclude_list._deserialize_aws_json_1_1(
                data["Exclude"]
            )
        )
    return out
