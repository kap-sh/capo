"""Generated from Smithy shape ``com.amazonaws.glue#ListConnectionTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.connection_type_list
    import capo_glue.types.next_token


class ListConnectionTypesResponse(TypedDict, closed=True):
    connection_types: NotRequired[
        "capo_glue.types.connection_type_list.ConnectionTypeList"
    ]
    """<p>A list of <code>ConnectionTypeBrief</code> objects containing brief information about the supported connection types.</p>"""
    next_token: NotRequired["capo_glue.types.next_token.NextToken"]
    """<p>A continuation token, if the current list segment is not the last.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListConnectionTypesResponse:
    out: ListConnectionTypesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionTypes") is not None:
        import capo_glue.types.connection_type_list

        out["connection_types"] = (
            capo_glue.types.connection_type_list._deserialize_aws_json_1_1(
                data["ConnectionTypes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
