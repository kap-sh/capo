"""Generated from Smithy shape ``com.amazonaws.proton#GetEnvironmentTemplateOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.environment_template


class GetEnvironmentTemplateOutput(TypedDict, closed=True):
    environment_template: "capo_proton.types.environment_template.EnvironmentTemplate"
    """<p>The detailed data of the requested environment template.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetEnvironmentTemplateOutput:
    out: GetEnvironmentTemplateOutput = {}  # type: ignore[typeddict-item]
    if data.get("environmentTemplate") is not None:
        import capo_proton.types.environment_template

        out["environment_template"] = (
            capo_proton.types.environment_template._deserialize_aws_json_1_0(
                data["environmentTemplate"]
            )
        )
    else:
        raise DeserializationError(
            "GetEnvironmentTemplateOutput.environment_template required"
        )
    return out


def _redact_sensitive(value: GetEnvironmentTemplateOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_template" in value:
        import capo_proton.types.environment_template

        out["environment_template"] = (
            capo_proton.types.environment_template._redact_sensitive(
                value["environment_template"]
            )
        )
    return out
