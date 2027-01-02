"""Generated from Smithy shape ``com.amazonaws.securityir#UpdateResolverTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.case_id
    import capo_security_ir.types.resolver_type


class UpdateResolverTypeRequest(TypedDict, closed=True):
    case_id: "capo_security_ir.types.case_id.CaseId"
    """<p>Required element for UpdateResolverType to identify the case to update.</p>"""
    resolver_type: "capo_security_ir.types.resolver_type.ResolverType"
    """<p>Required element for UpdateResolverType to identify the new resolver.</p> <p>Valid values are <code>AWS</code> (for AWS-supported) or <code>Self</code> (for Self-managed). Note that you can only transition from Self-managed to AWS-supported. Attempting to change an AWS-supported case to Self-managed will result in an error.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateResolverTypeRequest) -> dict:
    out: dict = {}
    import capo_security_ir.types.resolver_type

    out["resolverType"] = capo_security_ir.types.resolver_type._serialize_json(
        value["resolver_type"]
    )
    return out
