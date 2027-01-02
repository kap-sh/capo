"""Generated from Smithy shape ``com.amazonaws.configservice#GetResourceConfigHistoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.configuration_item_list
    import capo_config_service.types.next_token


class GetResourceConfigHistoryResponse(TypedDict, closed=True):
    configuration_items: NotRequired[
        "capo_config_service.types.configuration_item_list.ConfigurationItemList"
    ]
    """<p>An array of <code>ConfigurationItems</code> Objects. Contatins the configuration history for one or more resources.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The string that you use in a subsequent request to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResourceConfigHistoryResponse:
    out: GetResourceConfigHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("configurationItems") is not None:
        import capo_config_service.types.configuration_item_list

        out["configuration_items"] = (
            capo_config_service.types.configuration_item_list._deserialize_aws_json_1_1(
                data["configurationItems"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
