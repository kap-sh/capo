"""Generated from Smithy shape ``com.amazonaws.configservice#PutStoredQueryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.stored_query
    import capo_config_service.types.tags_list


class PutStoredQueryRequest(TypedDict, closed=True):
    stored_query: "capo_config_service.types.stored_query.StoredQuery"
    """<p>A list of <code>StoredQuery</code> objects. The mandatory fields are <code>QueryName</code> and <code>Expression</code>.</p> <note> <p>When you are creating a query, you must provide a query name and an expression. When you are updating a query, you must provide a query name but updating the description is optional.</p> </note>"""
    tags: NotRequired["capo_config_service.types.tags_list.TagsList"]
    """<p>A list of <code>Tags</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutStoredQueryRequest) -> dict:
    out: dict = {}
    import capo_config_service.types.stored_query

    out["StoredQuery"] = capo_config_service.types.stored_query._serialize_aws_json_1_1(
        value["stored_query"]
    )
    if "tags" in value:
        import capo_config_service.types.tags_list

        out["Tags"] = capo_config_service.types.tags_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
