"""Generated from Smithy shape ``com.amazonaws.datazone#ListEnvironmentBlueprintsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.environment_blueprint_name
    import capo_datazone.types.max_results
    import capo_datazone.types.pagination_token


class ListEnvironmentBlueprintsInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain.</p>"""
    max_results: NotRequired["capo_datazone.types.max_results.MaxResults"]
    """<p>The maximum number of blueprints to return in a single call to <code>ListEnvironmentBlueprints</code>. When the number of blueprints to be listed is greater than the value of <code>MaxResults</code>, the response contains a <code>NextToken</code> value that you can use in a subsequent call to <code>ListEnvironmentBlueprints</code> to list the next set of blueprints.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of blueprints in the environment is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of blueprints in the environment, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListEnvironmentBlueprints</code>to list the next set of blueprints.</p>"""
    name: NotRequired[
        "capo_datazone.types.environment_blueprint_name.EnvironmentBlueprintName"
    ]
    """<p>The name of the Amazon DataZone environment.</p>"""
    managed: NotRequired["bool"]
    """<p>Specifies whether the environment blueprint is managed by Amazon DataZone.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListEnvironmentBlueprintsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListEnvironmentBlueprintsInput:
    out: ListEnvironmentBlueprintsInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("managed") is not None:
        out["managed"] = data["managed"]
    return out
