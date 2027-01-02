"""Generated from Smithy shape ``com.amazonaws.continuum#CreateCodeFindingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_id
    import capo_continuum.types.finding_client_token


class CreateCodeFindingInput(TypedDict, closed=True):
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    ocsf_document: "object"
    """<p>The ocsf Document.</p>"""
    client_token: NotRequired[
        "capo_continuum.types.finding_client_token.FindingClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCodeFindingInput) -> dict:
    out: dict = {}
    out["ocsfDocument"] = value["ocsf_document"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
