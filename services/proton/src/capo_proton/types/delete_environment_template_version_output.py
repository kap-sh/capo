"""Generated from Smithy shape ``com.amazonaws.proton#DeleteEnvironmentTemplateVersionOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.environment_template_version


class DeleteEnvironmentTemplateVersionOutput(TypedDict, closed=True):
    environment_template_version: NotRequired[
        "capo_proton.types.environment_template_version.EnvironmentTemplateVersion"
    ]
    """<p>The detailed data of the environment template version being deleted.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteEnvironmentTemplateVersionOutput:
    out: DeleteEnvironmentTemplateVersionOutput = {}  # type: ignore[typeddict-item]
    if data.get("environmentTemplateVersion") is not None:
        import capo_proton.types.environment_template_version

        out["environment_template_version"] = (
            capo_proton.types.environment_template_version._deserialize_aws_json_1_0(
                data["environmentTemplateVersion"]
            )
        )
    return out


def _redact_sensitive(value: DeleteEnvironmentTemplateVersionOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_template_version" in value:
        import capo_proton.types.environment_template_version

        out["environment_template_version"] = (
            capo_proton.types.environment_template_version._redact_sensitive(
                value["environment_template_version"]
            )
        )
    return out
