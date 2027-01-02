"""Generated from Smithy shape ``com.amazonaws.connectcases#DeleteTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.domain_id
    import capo_connectcases.types.identifier_type
    import capo_connectcases.types.template_id


class DeleteTemplateRequest(TypedDict, closed=True):
    domain_id: "capo_connectcases.types.domain_id.DomainId"
    """<p>The unique identifier of the Cases domain.</p>"""
    template_id: "capo_connectcases.types.template_id.TemplateId"
    """<p>A unique identifier of a template.</p>"""
    identifier_type: NotRequired[
        "capo_connectcases.types.identifier_type.IdentifierType"
    ]
    """<p>Specifies how to read <code>templateId</code>. To identify the template by its name, set this to <code>NAME</code>. The default is <code>ID</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteTemplateRequest) -> dict:
    out: dict = {}
    return out
