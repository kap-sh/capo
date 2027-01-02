"""Generated from Smithy shape ``com.amazonaws.eventbridge#AppSyncParameters``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.graph_ql_operation


class AppSyncParameters(TypedDict, closed=True):
    graph_ql_operation: NotRequired[
        "capo_eventbridge.types.graph_ql_operation.GraphQLOperation"
    ]
    """<p>The GraphQL operation; that is, the query, mutation, or subscription to be parsed and executed by the GraphQL service.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/appsync/latest/devguide/graphql-architecture.html#graphql-operations">Operations</a> in the <i>AppSync User Guide</i>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AppSyncParameters) -> dict:
    out: dict = {}
    if "graph_ql_operation" in value:
        out["GraphQLOperation"] = value["graph_ql_operation"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AppSyncParameters:
    out: AppSyncParameters = {}  # type: ignore[typeddict-item]
    if data.get("GraphQLOperation") is not None:
        out["graph_ql_operation"] = data["GraphQLOperation"]
    return out


def _redact_sensitive(value: AppSyncParameters) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "graph_ql_operation" in value:
        out["graph_ql_operation"] = "*** Sensitive Data Redacted ***"
    return out
