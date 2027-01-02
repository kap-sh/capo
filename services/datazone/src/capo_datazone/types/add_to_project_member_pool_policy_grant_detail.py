"""Generated from Smithy shape ``com.amazonaws.datazone#AddToProjectMemberPoolPolicyGrantDetail``."""

from typing_extensions import NotRequired, TypedDict


class AddToProjectMemberPoolPolicyGrantDetail(TypedDict, closed=True):
    include_child_domain_units: NotRequired["bool"]
    """<p>Specifies whether the policy grant is applied to child domain units.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AddToProjectMemberPoolPolicyGrantDetail) -> dict:
    out: dict = {}
    if "include_child_domain_units" in value:
        out["includeChildDomainUnits"] = value["include_child_domain_units"]
    return out


def _deserialize_json(data: dict) -> AddToProjectMemberPoolPolicyGrantDetail:
    out: AddToProjectMemberPoolPolicyGrantDetail = {}  # type: ignore[typeddict-item]
    if data.get("includeChildDomainUnits") is not None:
        out["include_child_domain_units"] = data["includeChildDomainUnits"]
    return out
