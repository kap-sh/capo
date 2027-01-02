"""Generated from Smithy shape ``com.amazonaws.datazone#ListEnvironmentBlueprintConfigurationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.environment_blueprint_configurations
    import capo_datazone.types.pagination_token


class ListEnvironmentBlueprintConfigurationsOutput(TypedDict, closed=True):
    items: NotRequired[
        "capo_datazone.types.environment_blueprint_configurations.EnvironmentBlueprintConfigurations"
    ]
    """<p>The results of the <code>ListEnvironmentBlueprintConfigurations</code> action.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of blueprint configurations is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of configurations, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListEnvironmentBlueprintConfigurations</code> to list the next set of configurations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEnvironmentBlueprintConfigurationsOutput:
    out: ListEnvironmentBlueprintConfigurationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_datazone.types.environment_blueprint_configurations

        out["items"] = (
            capo_datazone.types.environment_blueprint_configurations._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
