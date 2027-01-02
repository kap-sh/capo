"""Generated from Smithy shape ``com.amazonaws.mwaa#GetEnvironmentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mwaa.types.environment_name


class GetEnvironmentInput(TypedDict, closed=True):
    name: "capo_mwaa.types.environment_name.EnvironmentName"
    """<p>The name of the Amazon MWAA environment. For example, <code>MyMWAAEnvironment</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEnvironmentInput) -> dict:
    out: dict = {}
    return out
