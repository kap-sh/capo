"""Generated from Smithy shape ``com.amazonaws.configservice#DeleteStoredQueryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.query_name


class DeleteStoredQueryRequest(TypedDict, closed=True):
    query_name: "capo_config_service.types.query_name.QueryName"
    """<p>The name of the query that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteStoredQueryRequest) -> dict:
    out: dict = {}
    out["QueryName"] = value["query_name"]
    return out
