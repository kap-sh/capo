"""Generated from Smithy shape ``com.amazonaws.mwaa#CreateCliTokenRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mwaa.types.environment_name


class CreateCliTokenRequest(TypedDict, closed=True):
    name: "capo_mwaa.types.environment_name.EnvironmentName"
    """<p>The name of the Amazon MWAA environment. For example, <code>MyMWAAEnvironment</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCliTokenRequest) -> dict:
    out: dict = {}
    return out
