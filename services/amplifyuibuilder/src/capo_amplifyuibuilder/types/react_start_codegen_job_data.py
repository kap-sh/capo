"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ReactStartCodegenJobData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.api_configuration
    import capo_amplifyuibuilder.types.js_module
    import capo_amplifyuibuilder.types.js_script
    import capo_amplifyuibuilder.types.js_target
    import capo_amplifyuibuilder.types.react_codegen_dependencies


class ReactStartCodegenJobData(TypedDict, closed=True):
    module: NotRequired["capo_amplifyuibuilder.types.js_module.JSModule"]
    """<p>The JavaScript module type.</p>"""
    target: NotRequired["capo_amplifyuibuilder.types.js_target.JSTarget"]
    """<p>The ECMAScript specification to use.</p>"""
    script: NotRequired["capo_amplifyuibuilder.types.js_script.JSScript"]
    """<p>The file type to use for a JavaScript project.</p>"""
    render_type_declarations: "bool"
    """<p>Specifies whether the code generation job should render type declaration files.</p>"""
    inline_source_map: "bool"
    """<p>Specifies whether the code generation job should render inline source maps.</p>"""
    api_configuration: NotRequired[
        "capo_amplifyuibuilder.types.api_configuration.ApiConfiguration"
    ]
    """<p>The API configuration for the code generation job.</p>"""
    dependencies: NotRequired[
        "capo_amplifyuibuilder.types.react_codegen_dependencies.ReactCodegenDependencies"
    ]
    """<p>Lists the dependency packages that may be required for the project code to run.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReactStartCodegenJobData) -> dict:
    out: dict = {}
    if "module" in value:
        import capo_amplifyuibuilder.types.js_module

        out["module"] = capo_amplifyuibuilder.types.js_module._serialize_json(
            value["module"]
        )
    if "target" in value:
        import capo_amplifyuibuilder.types.js_target

        out["target"] = capo_amplifyuibuilder.types.js_target._serialize_json(
            value["target"]
        )
    if "script" in value:
        import capo_amplifyuibuilder.types.js_script

        out["script"] = capo_amplifyuibuilder.types.js_script._serialize_json(
            value["script"]
        )
    out["renderTypeDeclarations"] = value.get("render_type_declarations", False)
    out["inlineSourceMap"] = value.get("inline_source_map", False)
    if "api_configuration" in value:
        import capo_amplifyuibuilder.types.api_configuration

        out["apiConfiguration"] = (
            capo_amplifyuibuilder.types.api_configuration._serialize_json(
                value["api_configuration"]
            )
        )
    if "dependencies" in value:
        import capo_amplifyuibuilder.types.react_codegen_dependencies

        out["dependencies"] = (
            capo_amplifyuibuilder.types.react_codegen_dependencies._serialize_json(
                value["dependencies"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ReactStartCodegenJobData:
    out: ReactStartCodegenJobData = {}  # type: ignore[typeddict-item]
    if data.get("module") is not None:
        import capo_amplifyuibuilder.types.js_module

        out["module"] = capo_amplifyuibuilder.types.js_module._deserialize_json(
            data["module"]
        )
    if data.get("target") is not None:
        import capo_amplifyuibuilder.types.js_target

        out["target"] = capo_amplifyuibuilder.types.js_target._deserialize_json(
            data["target"]
        )
    if data.get("script") is not None:
        import capo_amplifyuibuilder.types.js_script

        out["script"] = capo_amplifyuibuilder.types.js_script._deserialize_json(
            data["script"]
        )
    if data.get("renderTypeDeclarations") is not None:
        out["render_type_declarations"] = data["renderTypeDeclarations"]
    else:
        out["render_type_declarations"] = False
    if data.get("inlineSourceMap") is not None:
        out["inline_source_map"] = data["inlineSourceMap"]
    else:
        out["inline_source_map"] = False
    if data.get("apiConfiguration") is not None:
        import capo_amplifyuibuilder.types.api_configuration

        out["api_configuration"] = (
            capo_amplifyuibuilder.types.api_configuration._deserialize_json(
                data["apiConfiguration"]
            )
        )
    if data.get("dependencies") is not None:
        import capo_amplifyuibuilder.types.react_codegen_dependencies

        out["dependencies"] = (
            capo_amplifyuibuilder.types.react_codegen_dependencies._deserialize_json(
                data["dependencies"]
            )
        )
    return out
