"""Generated from Smithy shape ``com.amazonaws.glue#GetTableVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.get_table_versions_list
    import capo_glue.types.token


class GetTableVersionsResponse(TypedDict, closed=True):
    table_versions: NotRequired[
        "capo_glue.types.get_table_versions_list.GetTableVersionsList"
    ]
    """<p>A list of strings identifying available versions of the specified table.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if the list of available versions does not include the last one.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTableVersionsResponse:
    out: GetTableVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TableVersions") is not None:
        import capo_glue.types.get_table_versions_list

        out["table_versions"] = (
            capo_glue.types.get_table_versions_list._deserialize_aws_json_1_1(
                data["TableVersions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
