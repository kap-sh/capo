"""Generated from Smithy shape ``com.amazonaws.mgn#TemplateActionDocument``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.action_category
    import capo_mgn.types.action_description
    import capo_mgn.types.action_id
    import capo_mgn.types.bounded_string
    import capo_mgn.types.document_version
    import capo_mgn.types.operating_system_string
    import capo_mgn.types.order_type
    import capo_mgn.types.ssm_document_external_parameters
    import capo_mgn.types.ssm_document_parameters
    import capo_mgn.types.strictly_positive_integer


class TemplateActionDocument(TypedDict, closed=True):
    action_id: NotRequired["capo_mgn.types.action_id.ActionID"]
    """<p>Template post migration custom action ID.</p>"""
    action_name: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>Template post migration custom action name.</p>"""
    document_identifier: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>Template post migration custom action document identifier.</p>"""
    order: NotRequired["capo_mgn.types.order_type.OrderType"]
    """<p>Template post migration custom action order.</p>"""
    document_version: NotRequired["capo_mgn.types.document_version.DocumentVersion"]
    """<p>Template post migration custom action document version.</p>"""
    active: NotRequired["bool"]
    """<p>Template post migration custom action active status.</p>"""
    timeout_seconds: NotRequired[
        "capo_mgn.types.strictly_positive_integer.StrictlyPositiveInteger"
    ]
    """<p>Template post migration custom action timeout in seconds.</p>"""
    must_succeed_for_cutover: NotRequired["bool"]
    """<p>Template post migration custom action must succeed for cutover.</p>"""
    parameters: NotRequired[
        "capo_mgn.types.ssm_document_parameters.SsmDocumentParameters"
    ]
    """<p>Template post migration custom action parameters.</p>"""
    operating_system: NotRequired[
        "capo_mgn.types.operating_system_string.OperatingSystemString"
    ]
    """<p>Operating system eligible for this template post migration custom action.</p>"""
    external_parameters: NotRequired[
        "capo_mgn.types.ssm_document_external_parameters.SsmDocumentExternalParameters"
    ]
    """<p>Template post migration custom action external parameters.</p>"""
    description: NotRequired["capo_mgn.types.action_description.ActionDescription"]
    """<p>Template post migration custom action description.</p>"""
    category: NotRequired["capo_mgn.types.action_category.ActionCategory"]
    """<p>Template post migration custom action category.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TemplateActionDocument:
    out: TemplateActionDocument = {}  # type: ignore[typeddict-item]
    if data.get("actionID") is not None:
        out["action_id"] = data["actionID"]
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    if data.get("documentIdentifier") is not None:
        out["document_identifier"] = data["documentIdentifier"]
    if data.get("order") is not None:
        out["order"] = data["order"]
    if data.get("documentVersion") is not None:
        out["document_version"] = data["documentVersion"]
    if data.get("active") is not None:
        out["active"] = data["active"]
    if data.get("timeoutSeconds") is not None:
        out["timeout_seconds"] = data["timeoutSeconds"]
    if data.get("mustSucceedForCutover") is not None:
        out["must_succeed_for_cutover"] = data["mustSucceedForCutover"]
    if data.get("parameters") is not None:
        import capo_mgn.types.ssm_document_parameters

        out["parameters"] = capo_mgn.types.ssm_document_parameters._deserialize_json(
            data["parameters"]
        )
    if data.get("operatingSystem") is not None:
        out["operating_system"] = data["operatingSystem"]
    if data.get("externalParameters") is not None:
        import capo_mgn.types.ssm_document_external_parameters

        out["external_parameters"] = (
            capo_mgn.types.ssm_document_external_parameters._deserialize_json(
                data["externalParameters"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("category") is not None:
        out["category"] = data["category"]
    return out
