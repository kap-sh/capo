"""Generated from Smithy shape ``com.amazonaws.qconnect#DataRequestFulfillmentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.data_request_type
    import capo_qconnect.types.max_single_context_characters


class DataRequestFulfillmentConfiguration(TypedDict, closed=True):
    data_request_type: "capo_qconnect.types.data_request_type.DataRequestType"
    """<p>The data source that the context is fetched from.</p>"""
    max_single_context_characters: NotRequired[
        "capo_qconnect.types.max_single_context_characters.MaxSingleContextCharacters"
    ]
    """Maximum size in characters of this context when it is referenced individually in the prompt. Absent means the service per-context default of 100000 characters applies"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataRequestFulfillmentConfiguration) -> dict:
    out: dict = {}
    out["dataRequestType"] = value["data_request_type"]
    if "max_single_context_characters" in value:
        out["maxSingleContextCharacters"] = value["max_single_context_characters"]
    return out


def _deserialize_json(data: dict) -> DataRequestFulfillmentConfiguration:
    out: DataRequestFulfillmentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("dataRequestType") is not None:
        out["data_request_type"] = data["dataRequestType"]
    else:
        out["data_request_type"] = ""
    if data.get("maxSingleContextCharacters") is not None:
        out["max_single_context_characters"] = data["maxSingleContextCharacters"]
    return out
