"""Generated from Smithy shape ``com.amazonaws.assurance#RequirementComplianceStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The effective outcome of a requirement. Valid values:</p> <ul> <li> <p> <code>met</code> – The requirement is met.</p> </li> <li> <p> <code>partial</code> – The requirement is partially met.</p> </li> <li> <p> <code>not_met</code> – The requirement isn't met.</p> </li> <li> <p> <code>not_applicable</code> – The requirement doesn't apply to the project.</p> </li> <li> <p> <code>unable_to_assess</code> – No outcome could be determined for the requirement.</p> </li> </ul>"""
RequirementComplianceStatus: TypeAlias = Literal[
    "met",
    "partial",
    "not_met",
    "not_applicable",
    "unable_to_assess",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RequirementComplianceStatus) -> str:
    return value


def deserialize_cbor(data: str) -> RequirementComplianceStatus:
    return cast(RequirementComplianceStatus, data)
