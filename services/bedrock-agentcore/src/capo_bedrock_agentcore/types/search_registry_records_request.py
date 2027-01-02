"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#SearchRegistryRecordsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.metadata_filter_expression
    import capo_bedrock_agentcore.types.registry_id_list


class SearchRegistryRecordsRequest(TypedDict, closed=True):
    search_query: "str"
    """<p> The search query to find matching registry records.</p>"""
    registry_ids: "capo_bedrock_agentcore.types.registry_id_list.RegistryIdList"
    """<p> The list of registry identifiers to search within. Currently, you can specify exactly one registry identifier. You can provide either the full Amazon Web Services Resource Name (ARN) or the 12-character alphanumeric registry ID.</p>"""
    max_results: NotRequired["int"]
    """<p> The maximum number of records to return in a single call. Valid values are 1 through 20. The default value is 10.</p>"""
    filters: NotRequired[
        "capo_bedrock_agentcore.types.metadata_filter_expression.MetadataFilterExpression"
    ]
    """<p> A metadata filter expression to narrow search results. Uses structured JSON operators including field-level operators (<code>$eq</code>, <code>$ne</code>, <code>$in</code>) and logical operators (<code>$and</code>, <code>$or</code>) on filterable fields (<code>name</code>, <code>descriptorType</code>, <code>version</code>). For example, to filter by descriptor type: <code>{"descriptorType": {"$eq": "MCP"}}</code>. To combine filters: <code>{"$and": [{"descriptorType": {"$eq": "MCP"}}, {"name": {"$eq": "my-tool"}}]}</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchRegistryRecordsRequest) -> dict:
    out: dict = {}
    out["searchQuery"] = value["search_query"]
    import capo_bedrock_agentcore.types.registry_id_list

    out["registryIds"] = capo_bedrock_agentcore.types.registry_id_list._serialize_json(
        value["registry_ids"]
    )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "filters" in value:
        out["filters"] = value["filters"]
    return out
