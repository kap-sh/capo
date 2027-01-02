"""Generated from Smithy shape ``com.amazonaws.datazone#CreateDataProductRevisionOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.data_product_description
    import capo_datazone.types.data_product_id
    import capo_datazone.types.data_product_items
    import capo_datazone.types.data_product_name
    import capo_datazone.types.data_product_status
    import capo_datazone.types.domain_id
    import capo_datazone.types.form_output_list
    import capo_datazone.types.glossary_terms
    import capo_datazone.types.project_id
    import capo_datazone.types.revision


class CreateDataProductRevisionOutput(TypedDict, closed=True):
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain where data product revision is created.</p>"""
    id: "capo_datazone.types.data_product_id.DataProductId"
    """<p>The ID of the data product revision.</p>"""
    revision: "capo_datazone.types.revision.Revision"
    """<p>The revision of the data product revision.</p>"""
    owning_project_id: "capo_datazone.types.project_id.ProjectId"
    """<p>The ID of the owning project of the data product revision.</p>"""
    name: "capo_datazone.types.data_product_name.DataProductName"
    """<p>The name of the data product revision.</p>"""
    status: "capo_datazone.types.data_product_status.DataProductStatus"
    """<p>The status of the data product revision.</p>"""
    description: NotRequired[
        "capo_datazone.types.data_product_description.DataProductDescription"
    ]
    """<p>The description of the data product revision.</p>"""
    glossary_terms: NotRequired["capo_datazone.types.glossary_terms.GlossaryTerms"]
    """<p>The glossary terms of the data product revision.</p>"""
    items: NotRequired["capo_datazone.types.data_product_items.DataProductItems"]
    """<p>The data assets of the data product revision.</p>"""
    forms_output: NotRequired["capo_datazone.types.form_output_list.FormOutputList"]
    """<p>The metadata forms of the data product revision.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp at which the data product revision is created.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The user who created the data product revision.</p>"""
    first_revision_created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp at which the first revision of the data product is created.</p>"""
    first_revision_created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The user who created the first revision of the data product.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDataProductRevisionOutput:
    out: CreateDataProductRevisionOutput = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = ""
    if data.get("owningProjectId") is not None:
        out["owning_project_id"] = data["owningProjectId"]
    else:
        out["owning_project_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("status") is not None:
        import capo_datazone.types.data_product_status

        out["status"] = capo_datazone.types.data_product_status._deserialize_json(
            data["status"]
        )
    else:
        out["status"] = "CREATED"
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("glossaryTerms") is not None:
        import capo_datazone.types.glossary_terms

        out["glossary_terms"] = capo_datazone.types.glossary_terms._deserialize_json(
            data["glossaryTerms"]
        )
    if data.get("items") is not None:
        import capo_datazone.types.data_product_items

        out["items"] = capo_datazone.types.data_product_items._deserialize_json(
            data["items"]
        )
    if data.get("formsOutput") is not None:
        import capo_datazone.types.form_output_list

        out["forms_output"] = capo_datazone.types.form_output_list._deserialize_json(
            data["formsOutput"]
        )
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at._deserialize_json(
            data["createdAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("firstRevisionCreatedAt") is not None:
        import capo_datazone.types.created_at

        out["first_revision_created_at"] = (
            capo_datazone.types.created_at._deserialize_json(
                data["firstRevisionCreatedAt"]
            )
        )
    if data.get("firstRevisionCreatedBy") is not None:
        out["first_revision_created_by"] = data["firstRevisionCreatedBy"]
    return out


def _redact_sensitive(value: CreateDataProductRevisionOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "forms_output" in value:
        import capo_datazone.types.form_output_list

        out["forms_output"] = capo_datazone.types.form_output_list._redact_sensitive(
            value["forms_output"]
        )
    return out
