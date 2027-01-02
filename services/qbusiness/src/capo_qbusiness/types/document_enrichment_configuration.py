"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentEnrichmentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.hook_configuration
    import capo_qbusiness.types.inline_document_enrichment_configurations


class DocumentEnrichmentConfiguration(TypedDict, closed=True):
    inline_configurations: NotRequired[
        "capo_qbusiness.types.inline_document_enrichment_configurations.InlineDocumentEnrichmentConfigurations"
    ]
    """<p>Configuration information to alter document attributes or metadata fields and content when ingesting documents into Amazon Q Business.</p>"""
    pre_extraction_hook_configuration: NotRequired[
        "capo_qbusiness.types.hook_configuration.HookConfiguration"
    ]
    post_extraction_hook_configuration: NotRequired[
        "capo_qbusiness.types.hook_configuration.HookConfiguration"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentEnrichmentConfiguration) -> dict:
    out: dict = {}
    if "inline_configurations" in value:
        import capo_qbusiness.types.inline_document_enrichment_configurations

        out["inlineConfigurations"] = (
            capo_qbusiness.types.inline_document_enrichment_configurations._serialize_json(
                value["inline_configurations"]
            )
        )
    if "pre_extraction_hook_configuration" in value:
        import capo_qbusiness.types.hook_configuration

        out["preExtractionHookConfiguration"] = (
            capo_qbusiness.types.hook_configuration._serialize_json(
                value["pre_extraction_hook_configuration"]
            )
        )
    if "post_extraction_hook_configuration" in value:
        import capo_qbusiness.types.hook_configuration

        out["postExtractionHookConfiguration"] = (
            capo_qbusiness.types.hook_configuration._serialize_json(
                value["post_extraction_hook_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DocumentEnrichmentConfiguration:
    out: DocumentEnrichmentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("inlineConfigurations") is not None:
        import capo_qbusiness.types.inline_document_enrichment_configurations

        out["inline_configurations"] = (
            capo_qbusiness.types.inline_document_enrichment_configurations._deserialize_json(
                data["inlineConfigurations"]
            )
        )
    if data.get("preExtractionHookConfiguration") is not None:
        import capo_qbusiness.types.hook_configuration

        out["pre_extraction_hook_configuration"] = (
            capo_qbusiness.types.hook_configuration._deserialize_json(
                data["preExtractionHookConfiguration"]
            )
        )
    if data.get("postExtractionHookConfiguration") is not None:
        import capo_qbusiness.types.hook_configuration

        out["post_extraction_hook_configuration"] = (
            capo_qbusiness.types.hook_configuration._deserialize_json(
                data["postExtractionHookConfiguration"]
            )
        )
    return out
