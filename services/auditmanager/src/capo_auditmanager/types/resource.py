"""Generated from Smithy shape ``com.amazonaws.auditmanager#Resource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.generic_arn
    import capo_auditmanager.types.string


class Resource(TypedDict, closed=True):
    arn: NotRequired["capo_auditmanager.types.generic_arn.GenericArn"]
    """<p> The Amazon Resource Name (ARN) for the resource. </p>"""
    value: NotRequired["capo_auditmanager.types.string.String"]
    """<p> The value of the resource. </p>"""
    compliance_check: NotRequired["capo_auditmanager.types.string.String"]
    """<p> The evaluation status for a resource that was assessed when collecting compliance check evidence. </p> <ul> <li> <p>Audit Manager classes the resource as non-compliant if Security Hub CSPM reports a <i>Fail</i> result, or if Config reports a <i>Non-compliant</i> result.</p> </li> <li> <p>Audit Manager classes the resource as compliant if Security Hub CSPM reports a <i>Pass</i> result, or if Config reports a <i>Compliant</i> result.</p> </li> <li> <p>If a compliance check isn't available or applicable, then no compliance evaluation can be made for that resource. This is the case if a resource assessment uses Config or Security Hub CSPM as the underlying data source type, but those services aren't enabled. This is also the case if the resource assessment uses an underlying data source type that doesn't support compliance checks (such as manual evidence, Amazon Web Services API calls, or CloudTrail). </p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Resource:
    out: Resource = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("complianceCheck") is not None:
        out["compliance_check"] = data["complianceCheck"]
    return out
