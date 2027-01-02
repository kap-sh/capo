"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#ListConfiguredModelAlgorithmsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.configured_model_algorithm_list
    import capo_cleanroomsml.types.next_token


class ListConfiguredModelAlgorithmsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_cleanroomsml.types.next_token.NextToken"]
    """<p>The token value used to access the next page of results.</p>"""
    configured_model_algorithms: "capo_cleanroomsml.types.configured_model_algorithm_list.ConfiguredModelAlgorithmList"
    """<p>The list of configured model algorithms.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfiguredModelAlgorithmsResponse:
    out: ListConfiguredModelAlgorithmsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("configuredModelAlgorithms") is not None:
        import capo_cleanroomsml.types.configured_model_algorithm_list

        out["configured_model_algorithms"] = (
            capo_cleanroomsml.types.configured_model_algorithm_list._deserialize_json(
                data["configuredModelAlgorithms"]
            )
        )
    else:
        out["configured_model_algorithms"] = []
    return out
