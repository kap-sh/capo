"""Generated from Smithy shape ``com.amazonaws.datazone#ListEnvironmentsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.environment_summaries
    import capo_datazone.types.pagination_token


class ListEnvironmentsOutput(TypedDict, closed=True):
    items: "capo_datazone.types.environment_summaries.EnvironmentSummaries"
    """<p>The results of the <code>ListEnvironments</code> action.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of environments is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of environments, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListEnvironments</code> to list the next set of environments.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEnvironmentsOutput:
    out: ListEnvironmentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_datazone.types.environment_summaries

        out["items"] = capo_datazone.types.environment_summaries._deserialize_json(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListEnvironmentsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_datazone.types.environment_summaries

        out["items"] = capo_datazone.types.environment_summaries._redact_sensitive(
            value["items"]
        )
    return out
