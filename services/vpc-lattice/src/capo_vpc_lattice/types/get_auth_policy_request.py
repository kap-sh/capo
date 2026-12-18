"""Generated from Smithy shape ``com.amazonaws.vpclattice#GetAuthPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.resource_identifier


class GetAuthPolicyRequest(TypedDict, closed=True):
    resource_identifier: "capo_vpc_lattice.types.resource_identifier.ResourceIdentifier"
    """<p>The ID or ARN of the service network or service.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAuthPolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAuthPolicyRequest:
    out: GetAuthPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceIdentifier") is not None:
        out["resource_identifier"] = data["resourceIdentifier"]
    else:
        out["resource_identifier"] = ""
    return out
