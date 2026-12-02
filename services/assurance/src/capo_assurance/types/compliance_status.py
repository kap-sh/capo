"""Generated from Smithy shape ``com.amazonaws.assurance#ComplianceStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The effective compliance outcome of a control in a project, independent of the state of any assessment run. Valid values:</p> <ul> <li> <p> <code>COMPLIANT</code> – The most recent assessment found that every applicable requirement is met.</p> </li> <li> <p> <code>NEEDS_ATTENTION</code> – The most recent assessment found at least one applicable requirement that isn't met. If you then mark that requirement not applicable, the status doesn't change until the next assessment.</p> </li> <li> <p> <code>NOT_APPLICABLE</code> – The control, or every one of its requirements, doesn't apply to the project.</p> </li> <li> <p> <code>NOT_ASSESSED</code> – No finished assessment has produced an outcome for the control.</p> </li> </ul>"""
ComplianceStatus: TypeAlias = Literal[
    "COMPLIANT",
    "NEEDS_ATTENTION",
    "NOT_APPLICABLE",
    "NOT_ASSESSED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ComplianceStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ComplianceStatus:
    return cast(ComplianceStatus, data)
