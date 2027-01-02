"""Generated from Smithy shape ``com.amazonaws.datazone#CreateDataProductRevisionInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.client_token
    import capo_datazone.types.data_product_description
    import capo_datazone.types.data_product_id
    import capo_datazone.types.data_product_items
    import capo_datazone.types.data_product_name
    import capo_datazone.types.domain_id
    import capo_datazone.types.form_input_list
    import capo_datazone.types.glossary_terms


class CreateDataProductRevisionInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain where the data product revision is created.</p>"""
    identifier: "capo_datazone.types.data_product_id.DataProductId"
    """<p>The ID of the data product revision.</p>"""
    name: "capo_datazone.types.data_product_name.DataProductName"
    """<p>The name of the data product revision.</p>"""
    description: NotRequired[
        "capo_datazone.types.data_product_description.DataProductDescription"
    ]
    """<p>The description of the data product revision.</p>"""
    glossary_terms: NotRequired["capo_datazone.types.glossary_terms.GlossaryTerms"]
    """<p>The glossary terms of the data product revision.</p>"""
    items: NotRequired["capo_datazone.types.data_product_items.DataProductItems"]
    """<p>The data assets of the data product revision.</p>"""
    forms_input: NotRequired["capo_datazone.types.form_input_list.FormInputList"]
    """<p>The metadata forms of the data product revision.</p>"""
    client_token: NotRequired["capo_datazone.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDataProductRevisionInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "glossary_terms" in value:
        import capo_datazone.types.glossary_terms

        out["glossaryTerms"] = capo_datazone.types.glossary_terms._serialize_json(
            value["glossary_terms"]
        )
    if "items" in value:
        import capo_datazone.types.data_product_items

        out["items"] = capo_datazone.types.data_product_items._serialize_json(
            value["items"]
        )
    if "forms_input" in value:
        import capo_datazone.types.form_input_list

        out["formsInput"] = capo_datazone.types.form_input_list._serialize_json(
            value["forms_input"]
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def _redact_sensitive(value: CreateDataProductRevisionInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "forms_input" in value:
        out["forms_input"] = "*** Sensitive Data Redacted ***"
    return out
