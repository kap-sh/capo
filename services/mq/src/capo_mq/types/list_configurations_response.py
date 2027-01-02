"""Generated from Smithy shape ``com.amazonaws.mq#ListConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__integer
    import capo_mq.types.__list_of_configuration
    import capo_mq.types.__string


class ListConfigurationsResponse(TypedDict, closed=True):
    configurations: NotRequired[
        "capo_mq.types.__list_of_configuration.__listOfConfiguration"
    ]
    """<p>The list of all revisions for the specified configuration.</p>"""
    max_results: NotRequired["capo_mq.types.__integer.__integer"]
    """<p>The maximum number of configurations that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100.</p>"""
    next_token: NotRequired["capo_mq.types.__string.__string"]
    """<p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationsResponse:
    out: ListConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("configurations") is not None:
        import capo_mq.types.__list_of_configuration

        out["configurations"] = capo_mq.types.__list_of_configuration._deserialize_json(
            data["configurations"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
