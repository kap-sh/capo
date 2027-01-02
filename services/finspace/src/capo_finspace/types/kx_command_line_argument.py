"""Generated from Smithy shape ``com.amazonaws.finspace#KxCommandLineArgument``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_command_line_argument_key
    import capo_finspace.types.kx_command_line_argument_value


class KxCommandLineArgument(TypedDict, closed=True):
    key: NotRequired[
        "capo_finspace.types.kx_command_line_argument_key.KxCommandLineArgumentKey"
    ]
    """<p>The name of the key.</p>"""
    value: NotRequired[
        "capo_finspace.types.kx_command_line_argument_value.KxCommandLineArgumentValue"
    ]
    """<p>The value of the key.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KxCommandLineArgument) -> dict:
    out: dict = {}
    if "key" in value:
        out["key"] = value["key"]
    if "value" in value:
        out["value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> KxCommandLineArgument:
    out: KxCommandLineArgument = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
