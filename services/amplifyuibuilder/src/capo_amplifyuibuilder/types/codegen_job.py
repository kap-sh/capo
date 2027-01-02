"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CodegenJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifyuibuilder.types.app_id
    import capo_amplifyuibuilder.types.codegen_dependencies
    import capo_amplifyuibuilder.types.codegen_feature_flags
    import capo_amplifyuibuilder.types.codegen_job_asset
    import capo_amplifyuibuilder.types.codegen_job_generic_data_schema
    import capo_amplifyuibuilder.types.codegen_job_render_config
    import capo_amplifyuibuilder.types.codegen_job_status
    import capo_amplifyuibuilder.types.tags
    import capo_amplifyuibuilder.types.uuid


class CodegenJob(TypedDict, closed=True):
    id: "capo_amplifyuibuilder.types.uuid.Uuid"
    """<p>The unique ID for the code generation job.</p>"""
    app_id: "capo_amplifyuibuilder.types.app_id.AppId"
    """<p>The ID of the Amplify app associated with the code generation job.</p>"""
    environment_name: "str"
    """<p>The name of the backend environment associated with the code generation job.</p>"""
    render_config: NotRequired[
        "capo_amplifyuibuilder.types.codegen_job_render_config.CodegenJobRenderConfig"
    ]
    generic_data_schema: NotRequired[
        "capo_amplifyuibuilder.types.codegen_job_generic_data_schema.CodegenJobGenericDataSchema"
    ]
    auto_generate_forms: NotRequired["bool"]
    """<p>Specifies whether to autogenerate forms in the code generation job.</p>"""
    features: NotRequired[
        "capo_amplifyuibuilder.types.codegen_feature_flags.CodegenFeatureFlags"
    ]
    status: NotRequired[
        "capo_amplifyuibuilder.types.codegen_job_status.CodegenJobStatus"
    ]
    """<p>The status of the code generation job.</p>"""
    status_message: NotRequired["str"]
    """<p>The customized status message for the code generation job.</p>"""
    asset: NotRequired["capo_amplifyuibuilder.types.codegen_job_asset.CodegenJobAsset"]
    """<p>The <code>CodegenJobAsset</code> to use for the code generation job.</p>"""
    tags: NotRequired["capo_amplifyuibuilder.types.tags.Tags"]
    """<p>One or more key-value pairs to use when tagging the code generation job.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The time that the code generation job was created.</p>"""
    modified_at: NotRequired["datetime.datetime"]
    """<p>The time that the code generation job was modified.</p>"""
    dependencies: NotRequired[
        "capo_amplifyuibuilder.types.codegen_dependencies.CodegenDependencies"
    ]
    """<p>Lists the dependency packages that may be required for the project code to run.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodegenJob:
    out: CodegenJob = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("environmentName") is not None:
        out["environment_name"] = data["environmentName"]
    else:
        out["environment_name"] = ""
    if data.get("renderConfig") is not None:
        import capo_amplifyuibuilder.types.codegen_job_render_config

        out["render_config"] = (
            capo_amplifyuibuilder.types.codegen_job_render_config._deserialize_json(
                data["renderConfig"]
            )
        )
    if data.get("genericDataSchema") is not None:
        import capo_amplifyuibuilder.types.codegen_job_generic_data_schema

        out["generic_data_schema"] = (
            capo_amplifyuibuilder.types.codegen_job_generic_data_schema._deserialize_json(
                data["genericDataSchema"]
            )
        )
    if data.get("autoGenerateForms") is not None:
        out["auto_generate_forms"] = data["autoGenerateForms"]
    if data.get("features") is not None:
        import capo_amplifyuibuilder.types.codegen_feature_flags

        out["features"] = (
            capo_amplifyuibuilder.types.codegen_feature_flags._deserialize_json(
                data["features"]
            )
        )
    if data.get("status") is not None:
        import capo_amplifyuibuilder.types.codegen_job_status

        out["status"] = (
            capo_amplifyuibuilder.types.codegen_job_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("asset") is not None:
        import capo_amplifyuibuilder.types.codegen_job_asset

        out["asset"] = capo_amplifyuibuilder.types.codegen_job_asset._deserialize_json(
            data["asset"]
        )
    if data.get("tags") is not None:
        import capo_amplifyuibuilder.types.tags

        out["tags"] = capo_amplifyuibuilder.types.tags._deserialize_json(data["tags"])
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("modifiedAt") is not None:
        import datetime

        out["modified_at"] = datetime.datetime.fromisoformat(
            data["modifiedAt"].replace("Z", "+00:00")
        )
    if data.get("dependencies") is not None:
        import capo_amplifyuibuilder.types.codegen_dependencies

        out["dependencies"] = (
            capo_amplifyuibuilder.types.codegen_dependencies._deserialize_json(
                data["dependencies"]
            )
        )
    return out
