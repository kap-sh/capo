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
def serialize_json(value: CreateCodeFindingInput) -> dict:
    out: dict = {}
    out["ocsfDocument"] = value["ocsf_document"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateCodeFindingInput:
    out: CreateCodeFindingInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("ocsfDocument") is not None:
        out["ocsf_document"] = data["ocsfDocument"]
    else:
        out["ocsf_document"] = None
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
