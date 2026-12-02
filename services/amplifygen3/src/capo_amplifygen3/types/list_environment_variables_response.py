"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListEnvironmentVariablesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_variable_output_list
    import capo_amplifygen3.types.next_token


class ListEnvironmentVariablesResponse(TypedDict, closed=True):
    environment_variables: "capo_amplifygen3.types.environment_variable_output_list.EnvironmentVariableOutputList"
    """<p>The environment variables.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListEnvironmentVariablesResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.environment_variable_output_list

    out["EnvironmentVariables"] = (
        capo_amplifygen3.types.environment_variable_output_list.serialize_json(
            value["environment_variables"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListEnvironmentVariablesResponse:
    out: ListEnvironmentVariablesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EnvironmentVariables") is not None:
        import capo_amplifygen3.types.environment_variable_output_list

        out["environment_variables"] = (
            capo_amplifygen3.types.environment_variable_output_list.deserialize_json(
                data["EnvironmentVariables"]
            )
        )
    else:
        out["environment_variables"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: ListEnvironmentVariablesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_variables" in value:
        import capo_amplifygen3.types.environment_variable_output_list

        out["environment_variables"] = (
            capo_amplifygen3.types.environment_variable_output_list.redact_sensitive(
                value["environment_variables"]
            )
        )
    return out
