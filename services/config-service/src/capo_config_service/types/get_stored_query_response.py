"""Generated from Smithy shape ``com.amazonaws.configservice#GetStoredQueryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.stored_query


class GetStoredQueryResponse(TypedDict, closed=True):
    stored_query: NotRequired["capo_config_service.types.stored_query.StoredQuery"]
    """<p>Returns a <code>StoredQuery</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetStoredQueryResponse:
    out: GetStoredQueryResponse = {}  # type: ignore[typeddict-item]
    if data.get("StoredQuery") is not None:
        import capo_config_service.types.stored_query

        out["stored_query"] = (
            capo_config_service.types.stored_query._deserialize_aws_json_1_1(
                data["StoredQuery"]
            )
        )
    return out
