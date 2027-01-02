"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#UnshareApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.__string


class UnshareApplicationRequest(TypedDict, closed=True):
    application_id: "capo_serverlessapplicationrepository.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the application.</p>"""
    organization_id: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    """<p>The AWS Organization ID to unshare the application from.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UnshareApplicationRequest) -> dict:
    out: dict = {}
    if "organization_id" in value:
        out["organizationId"] = value["organization_id"]
    return out
