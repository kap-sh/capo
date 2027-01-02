"""Generated from Smithy shape ``com.amazonaws.cloudtrail#GenerateQueryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.account_id
    import capo_cloudtrail.types.query_alias
    import capo_cloudtrail.types.query_statement


class GenerateQueryResponse(TypedDict, closed=True):
    query_statement: NotRequired["capo_cloudtrail.types.query_statement.QueryStatement"]
    """<p> The SQL query statement generated from the prompt. </p>"""
    query_alias: NotRequired["capo_cloudtrail.types.query_alias.QueryAlias"]
    """<p> An alias that identifies the prompt. When you run the <code>StartQuery</code> operation, you can pass in either the <code>QueryAlias</code> or <code>QueryStatement</code> parameter. </p>"""
    event_data_store_owner_account_id: NotRequired[
        "capo_cloudtrail.types.account_id.AccountId"
    ]
    """<p> The account ID of the event data store owner. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GenerateQueryResponse:
    out: GenerateQueryResponse = {}  # type: ignore[typeddict-item]
    if data.get("QueryStatement") is not None:
        out["query_statement"] = data["QueryStatement"]
    if data.get("QueryAlias") is not None:
        out["query_alias"] = data["QueryAlias"]
    if data.get("EventDataStoreOwnerAccountId") is not None:
        out["event_data_store_owner_account_id"] = data["EventDataStoreOwnerAccountId"]
    return out
