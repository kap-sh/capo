"""Generated from Smithy shape ``com.amazonaws.securityhub#AssociationStateDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AssociationStateDetails(TypedDict, closed=True):
    state: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The state of the association. </p>"""
    status_message: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The status message, if applicable. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociationStateDetails) -> dict:
    out: dict = {}
    if "state" in value:
        out["State"] = value["state"]
    if "status_message" in value:
        out["StatusMessage"] = value["status_message"]
    return out


def _deserialize_json(data: dict) -> AssociationStateDetails:
    out: AssociationStateDetails = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
