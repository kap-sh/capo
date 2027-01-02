"""Generated from Smithy shape ``com.amazonaws.mq#ListConfigurationRevisionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__integer
    import capo_mq.types.__list_of_configuration_revision
    import capo_mq.types.__string


class ListConfigurationRevisionsResponse(TypedDict, closed=True):
    configuration_id: NotRequired["capo_mq.types.__string.__string"]
    """<p>The unique ID that Amazon MQ generates for the configuration.</p>"""
    max_results: NotRequired["capo_mq.types.__integer.__integer"]
    """<p>The maximum number of configuration revisions that can be returned per page (20 by default). This value must be an integer from 5 to 100.</p>"""
    next_token: NotRequired["capo_mq.types.__string.__string"]
    """<p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>"""
    revisions: NotRequired[
        "capo_mq.types.__list_of_configuration_revision.__listOfConfigurationRevision"
    ]
    """<p>The list of all revisions for the specified configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationRevisionsResponse:
    out: ListConfigurationRevisionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("configurationId") is not None:
        out["configuration_id"] = data["configurationId"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("revisions") is not None:
        import capo_mq.types.__list_of_configuration_revision

        out["revisions"] = (
            capo_mq.types.__list_of_configuration_revision._deserialize_json(
                data["revisions"]
            )
        )
    return out
