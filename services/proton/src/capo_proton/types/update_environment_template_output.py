"""Generated from Smithy shape ``com.amazonaws.proton#UpdateEnvironmentTemplateOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.environment_template


class UpdateEnvironmentTemplateOutput(TypedDict, closed=True):
    environment_template: "capo_proton.types.environment_template.EnvironmentTemplate"
    """<p>The environment template detail data that's returned by Proton.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateEnvironmentTemplateOutput:
    out: UpdateEnvironmentTemplateOutput = {}  # type: ignore[typeddict-item]
    if data.get("environmentTemplate") is not None:
        import capo_proton.types.environment_template

        out["environment_template"] = (
            capo_proton.types.environment_template._deserialize_aws_json_1_0(
                data["environmentTemplate"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateEnvironmentTemplateOutput.environment_template required"
        )
    return out


def _redact_sensitive(value: UpdateEnvironmentTemplateOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_template" in value:
        import capo_proton.types.environment_template

        out["environment_template"] = (
            capo_proton.types.environment_template._redact_sensitive(
                value["environment_template"]
            )
        )
    return out
