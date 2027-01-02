"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#CreateFlowTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.definition_document
    import capo_iotthingsgraph.types.version


class CreateFlowTemplateRequest(TypedDict, closed=True):
    definition: "capo_iotthingsgraph.types.definition_document.DefinitionDocument"
    """<p>The workflow <code>DefinitionDocument</code>.</p>"""
    compatible_namespace_version: NotRequired[
        "capo_iotthingsgraph.types.version.Version"
    ]
    """<p>The namespace version in which the workflow is to be created.</p> <p>If no value is specified, the latest version is used by default.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateFlowTemplateRequest) -> dict:
    out: dict = {}
    import capo_iotthingsgraph.types.definition_document

    out["definition"] = (
        capo_iotthingsgraph.types.definition_document._serialize_aws_json_1_1(
            value["definition"]
        )
    )
    if "compatible_namespace_version" in value:
        out["compatibleNamespaceVersion"] = value["compatible_namespace_version"]
    return out
