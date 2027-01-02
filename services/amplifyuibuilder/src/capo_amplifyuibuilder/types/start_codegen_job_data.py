"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#StartCodegenJobData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.codegen_feature_flags
    import capo_amplifyuibuilder.types.codegen_job_generic_data_schema
    import capo_amplifyuibuilder.types.codegen_job_render_config
    import capo_amplifyuibuilder.types.tags


class StartCodegenJobData(TypedDict, closed=True):
    render_config: (
        "capo_amplifyuibuilder.types.codegen_job_render_config.CodegenJobRenderConfig"
    )
    """<p>The code generation configuration for the codegen job.</p>"""
    generic_data_schema: NotRequired[
        "capo_amplifyuibuilder.types.codegen_job_generic_data_schema.CodegenJobGenericDataSchema"
    ]
    """<p>The data schema to use for a code generation job.</p>"""
    auto_generate_forms: NotRequired["bool"]
    """<p>Specifies whether to autogenerate forms in the code generation job.</p>"""
    features: NotRequired[
        "capo_amplifyuibuilder.types.codegen_feature_flags.CodegenFeatureFlags"
    ]
    """<p>The feature flags for a code generation job.</p>"""
    tags: NotRequired["capo_amplifyuibuilder.types.tags.Tags"]
    """<p>One or more key-value pairs to use when tagging the code generation job data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartCodegenJobData) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.codegen_job_render_config

    out["renderConfig"] = (
        capo_amplifyuibuilder.types.codegen_job_render_config._serialize_json(
            value["render_config"]
        )
    )
    if "generic_data_schema" in value:
        import capo_amplifyuibuilder.types.codegen_job_generic_data_schema

        out["genericDataSchema"] = (
            capo_amplifyuibuilder.types.codegen_job_generic_data_schema._serialize_json(
                value["generic_data_schema"]
            )
        )
    if "auto_generate_forms" in value:
        out["autoGenerateForms"] = value["auto_generate_forms"]
    if "features" in value:
        import capo_amplifyuibuilder.types.codegen_feature_flags

        out["features"] = (
            capo_amplifyuibuilder.types.codegen_feature_flags._serialize_json(
                value["features"]
            )
        )
    if "tags" in value:
        import capo_amplifyuibuilder.types.tags

        out["tags"] = capo_amplifyuibuilder.types.tags._serialize_json(value["tags"])
    return out
