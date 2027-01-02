"""Generated from Smithy shape ``com.amazonaws.datazone#CreateEnvironmentProfilePolicyGrantDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_unit_id


class CreateEnvironmentProfilePolicyGrantDetail(TypedDict, closed=True):
    domain_unit_id: NotRequired["capo_datazone.types.domain_unit_id.DomainUnitId"]
    """<p>The ID of the domain unit.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateEnvironmentProfilePolicyGrantDetail) -> dict:
    out: dict = {}
    if "domain_unit_id" in value:
        out["domainUnitId"] = value["domain_unit_id"]
    return out


def _deserialize_json(data: dict) -> CreateEnvironmentProfilePolicyGrantDetail:
    out: CreateEnvironmentProfilePolicyGrantDetail = {}  # type: ignore[typeddict-item]
    if data.get("domainUnitId") is not None:
        out["domain_unit_id"] = data["domainUnitId"]
    return out
