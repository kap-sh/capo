"""Generated from Smithy shape ``com.amazonaws.organizations#UpdateResponsibilityTransferRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.responsibility_transfer_id
    import capo_organizations.types.responsibility_transfer_name


class UpdateResponsibilityTransferRequest(TypedDict, closed=True):
    id: "capo_organizations.types.responsibility_transfer_id.ResponsibilityTransferId"
    """<p>ID for the transfer.</p>"""
    name: "capo_organizations.types.responsibility_transfer_name.ResponsibilityTransferName"
    """<p>New name you want to assign to the transfer.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateResponsibilityTransferRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    return out


def _redact_sensitive(value: UpdateResponsibilityTransferRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
