"""Generated from Smithy shape ``com.amazonaws.lambda#Environment``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.environment_variables


class Environment(TypedDict, closed=True):
    variables: NotRequired[
        "capo_lambda.types.environment_variables.EnvironmentVariables"
    ]
    """<p>Environment variable key-value pairs. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html">Using Lambda environment variables</a>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Environment) -> dict:
    out: dict = {}
    if "variables" in value:
        import capo_lambda.types.environment_variables

        out["Variables"] = capo_lambda.types.environment_variables._serialize_json(
            value["variables"]
        )
    return out


def _redact_sensitive(value: Environment) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "variables" in value:
        out["variables"] = "*** Sensitive Data Redacted ***"
    return out
