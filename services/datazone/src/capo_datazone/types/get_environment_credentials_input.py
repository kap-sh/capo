"""Generated from Smithy shape ``com.amazonaws.datazone#GetEnvironmentCredentialsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.environment_id


class GetEnvironmentCredentialsInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which this environment and its credentials exist.</p>"""
    environment_identifier: "capo_datazone.types.environment_id.EnvironmentId"
    """<p>The ID of the environment whose credentials this operation gets.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEnvironmentCredentialsInput) -> dict:
    out: dict = {}
    return out
