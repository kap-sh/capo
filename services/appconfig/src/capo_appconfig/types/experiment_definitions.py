"""Generated from Smithy shape ``com.amazonaws.appconfig#ExperimentDefinitions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.experiment_definition_list
    import capo_appconfig.types.next_token


class ExperimentDefinitions(TypedDict, closed=True):
    items: NotRequired[
        "capo_appconfig.types.experiment_definition_list.ExperimentDefinitionList"
    ]
    """<p>The list of experiment definitions.</p>"""
    next_token: NotRequired["capo_appconfig.types.next_token.NextToken"]
    """<p>A token to use for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentDefinitions:
    out: ExperimentDefinitions = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_appconfig.types.experiment_definition_list

        out["items"] = (
            capo_appconfig.types.experiment_definition_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
