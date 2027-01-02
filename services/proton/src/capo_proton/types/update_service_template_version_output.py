"""Generated from Smithy shape ``com.amazonaws.proton#UpdateServiceTemplateVersionOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.service_template_version


class UpdateServiceTemplateVersionOutput(TypedDict, closed=True):
    service_template_version: (
        "capo_proton.types.service_template_version.ServiceTemplateVersion"
    )
    """<p>The service template version detail data that's returned by Proton.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateServiceTemplateVersionOutput:
    out: UpdateServiceTemplateVersionOutput = {}  # type: ignore[typeddict-item]
    if data.get("serviceTemplateVersion") is not None:
        import capo_proton.types.service_template_version

        out["service_template_version"] = (
            capo_proton.types.service_template_version._deserialize_aws_json_1_0(
                data["serviceTemplateVersion"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateServiceTemplateVersionOutput.service_template_version required"
        )
    return out


def _redact_sensitive(value: UpdateServiceTemplateVersionOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "service_template_version" in value:
        import capo_proton.types.service_template_version

        out["service_template_version"] = (
            capo_proton.types.service_template_version._redact_sensitive(
                value["service_template_version"]
            )
        )
    return out
