"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SystemTemplateDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.definition_document
    import capo_iotthingsgraph.types.system_template_summary
    import capo_iotthingsgraph.types.version


class SystemTemplateDescription(TypedDict, closed=True):
    summary: NotRequired[
        "capo_iotthingsgraph.types.system_template_summary.SystemTemplateSummary"
    ]
    """<p>An object that contains summary information about a system.</p>"""
    definition: NotRequired[
        "capo_iotthingsgraph.types.definition_document.DefinitionDocument"
    ]
    """<p>The definition document of a system.</p>"""
    validated_namespace_version: NotRequired[
        "capo_iotthingsgraph.types.version.Version"
    ]
    """<p>The namespace version against which the system was validated. Use this value in your system instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SystemTemplateDescription:
    out: SystemTemplateDescription = {}  # type: ignore[typeddict-item]
    if data.get("summary") is not None:
        import capo_iotthingsgraph.types.system_template_summary

        out["summary"] = (
            capo_iotthingsgraph.types.system_template_summary._deserialize_aws_json_1_1(
                data["summary"]
            )
        )
    if data.get("definition") is not None:
        import capo_iotthingsgraph.types.definition_document

        out["definition"] = (
            capo_iotthingsgraph.types.definition_document._deserialize_aws_json_1_1(
                data["definition"]
            )
        )
    if data.get("validatedNamespaceVersion") is not None:
        out["validated_namespace_version"] = data["validatedNamespaceVersion"]
    return out
