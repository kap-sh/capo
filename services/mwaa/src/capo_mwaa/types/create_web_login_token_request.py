"""Generated from Smithy shape ``com.amazonaws.mwaa#CreateWebLoginTokenRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mwaa.types.environment_name


class CreateWebLoginTokenRequest(TypedDict, closed=True):
    name: "capo_mwaa.types.environment_name.EnvironmentName"
    """<p>The name of the Amazon MWAA environment. For example, <code>MyMWAAEnvironment</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateWebLoginTokenRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CreateWebLoginTokenRequest:
    out: CreateWebLoginTokenRequest = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out
