"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InputFile``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.file_source
    import capo_bedrock_agent_runtime.types.file_use_case


class InputFile(TypedDict, closed=True):
    name: "str"
    """<p>The name of the source file.</p>"""
    source: "capo_bedrock_agent_runtime.types.file_source.FileSource"
    """<p>Specifies where the files are located.</p>"""
    use_case: "capo_bedrock_agent_runtime.types.file_use_case.FileUseCase"
    """<p>Specifies how the source files will be used by the code interpreter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InputFile) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_bedrock_agent_runtime.types.file_source

    out["source"] = capo_bedrock_agent_runtime.types.file_source._serialize_json(
        value["source"]
    )
    import capo_bedrock_agent_runtime.types.file_use_case

    out["useCase"] = capo_bedrock_agent_runtime.types.file_use_case._serialize_json(
        value["use_case"]
    )
    return out


def _redact_sensitive(value: InputFile) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source" in value:
        import capo_bedrock_agent_runtime.types.file_source

        out["source"] = capo_bedrock_agent_runtime.types.file_source._redact_sensitive(
            value["source"]
        )
    return out
