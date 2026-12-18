"""Generated from Smithy shape ``com.amazonaws.bedrockagent#GetPromptRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.included_data
    import capo_bedrock_agent.types.prompt_identifier
    import capo_bedrock_agent.types.version


class GetPromptRequest(TypedDict, closed=True):
    prompt_identifier: "capo_bedrock_agent.types.prompt_identifier.PromptIdentifier"
    """<p>The unique identifier of the prompt.</p>"""
    prompt_version: NotRequired["capo_bedrock_agent.types.version.Version"]
    """<p>The version of the prompt about which you want to retrieve information. Omit this field to return information about the working draft of the prompt.</p>"""
    included_data: NotRequired["capo_bedrock_agent.types.included_data.IncludedData"]
    """<p>Controls the scope of data returned. Set to <code>METADATA_ONLY</code> to return only resource metadata. Set to <code>ALL_DATA</code> or omit this field to return the full response.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPromptRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPromptRequest:
    out: GetPromptRequest = {}  # type: ignore[typeddict-item]
    if data.get("promptIdentifier") is not None:
        out["prompt_identifier"] = data["promptIdentifier"]
    else:
        out["prompt_identifier"] = ""
    if data.get("promptVersion") is not None:
        out["prompt_version"] = data["promptVersion"]
    if data.get("includedData") is not None:
        import capo_bedrock_agent.types.included_data

        out["included_data"] = capo_bedrock_agent.types.included_data.deserialize_json(
            data["includedData"]
        )
    return out
