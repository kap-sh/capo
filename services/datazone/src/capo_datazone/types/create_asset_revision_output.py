"""Generated from Smithy shape ``com.amazonaws.datazone#CreateAssetRevisionOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.asset_id
    import capo_datazone.types.asset_listing_details
    import capo_datazone.types.asset_name
    import capo_datazone.types.asset_type_identifier
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.description
    import capo_datazone.types.domain_id
    import capo_datazone.types.external_identifier
    import capo_datazone.types.form_output_list
    import capo_datazone.types.glossary_terms
    import capo_datazone.types.governed_glossary_terms
    import capo_datazone.types.prediction_configuration
    import capo_datazone.types.project_id
    import capo_datazone.types.revision
    import capo_datazone.types.time_series_data_point_summary_form_output_list


class CreateAssetRevisionOutput(TypedDict, closed=True):
    id: "capo_datazone.types.asset_id.AssetId"
    """<p>The unique identifier of the asset revision.</p>"""
    name: "capo_datazone.types.asset_name.AssetName"
    """<p>The revised name of the asset.</p>"""
    type_identifier: "capo_datazone.types.asset_type_identifier.AssetTypeIdentifier"
    """<p>The identifier of the revision type.</p>"""
    type_revision: "capo_datazone.types.revision.Revision"
    """<p>The revision type of the asset.</p>"""
    external_identifier: NotRequired[
        "capo_datazone.types.external_identifier.ExternalIdentifier"
    ]
    """<p>The external identifier of the asset.</p>"""
    revision: "capo_datazone.types.revision.Revision"
    """<p>The revision of the asset.</p>"""
    description: NotRequired["capo_datazone.types.description.Description"]
    """<p>The revised asset description.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp of when the asset revision occured.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The Amazon DataZone user who performed the asset revision.</p>"""
    first_revision_created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp of when the first asset revision occured.</p>"""
    first_revision_created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The Amazon DataZone user who performed the first asset revision.</p>"""
    glossary_terms: NotRequired["capo_datazone.types.glossary_terms.GlossaryTerms"]
    """<p>The glossary terms that were attached to the asset as part of asset revision.</p>"""
    governed_glossary_terms: NotRequired[
        "capo_datazone.types.governed_glossary_terms.GovernedGlossaryTerms"
    ]
    """<p>The glossary terms in a restricted glossary.</p>"""
    owning_project_id: "capo_datazone.types.project_id.ProjectId"
    """<p>The unique identifier of the revised project that owns the asset.</p>"""
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The unique identifier of the Amazon DataZone domain where the asset was revised.</p>"""
    listing: NotRequired[
        "capo_datazone.types.asset_listing_details.AssetListingDetails"
    ]
    """<p>The details of an asset published in an Amazon DataZone catalog. </p>"""
    forms_output: "capo_datazone.types.form_output_list.FormOutputList"
    """<p>The metadata forms that were attached to the asset as part of the asset revision.</p>"""
    read_only_forms_output: NotRequired[
        "capo_datazone.types.form_output_list.FormOutputList"
    ]
    """<p>The read-only metadata forms that were attached to the asset as part of the asset revision.</p>"""
    latest_time_series_data_point_forms_output: NotRequired[
        "capo_datazone.types.time_series_data_point_summary_form_output_list.TimeSeriesDataPointSummaryFormOutputList"
    ]
    """<p>The latest data point that was imported into the time series form for the asset. </p>"""
    prediction_configuration: NotRequired[
        "capo_datazone.types.prediction_configuration.PredictionConfiguration"
    ]
    """<p>The configuration of the automatically generated business-friendly metadata for the asset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAssetRevisionOutput:
    out: CreateAssetRevisionOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("typeIdentifier") is not None:
        out["type_identifier"] = data["typeIdentifier"]
    else:
        out["type_identifier"] = ""
    if data.get("typeRevision") is not None:
        out["type_revision"] = data["typeRevision"]
    else:
        out["type_revision"] = ""
    if data.get("externalIdentifier") is not None:
        out["external_identifier"] = data["externalIdentifier"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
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
    if data.get("glossaryTerms") is not None:
        import capo_datazone.types.glossary_terms

        out["glossary_terms"] = capo_datazone.types.glossary_terms._deserialize_json(
            data["glossaryTerms"]
        )
    if data.get("governedGlossaryTerms") is not None:
        import capo_datazone.types.governed_glossary_terms

        out["governed_glossary_terms"] = (
            capo_datazone.types.governed_glossary_terms._deserialize_json(
                data["governedGlossaryTerms"]
            )
        )
    if data.get("owningProjectId") is not None:
        out["owning_project_id"] = data["owningProjectId"]
    else:
        out["owning_project_id"] = ""
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("listing") is not None:
        import capo_datazone.types.asset_listing_details

        out["listing"] = capo_datazone.types.asset_listing_details._deserialize_json(
            data["listing"]
        )
    if data.get("formsOutput") is not None:
        import capo_datazone.types.form_output_list

        out["forms_output"] = capo_datazone.types.form_output_list._deserialize_json(
            data["formsOutput"]
        )
    else:
        out["forms_output"] = []
    if data.get("readOnlyFormsOutput") is not None:
        import capo_datazone.types.form_output_list

        out["read_only_forms_output"] = (
            capo_datazone.types.form_output_list._deserialize_json(
                data["readOnlyFormsOutput"]
            )
        )
    if data.get("latestTimeSeriesDataPointFormsOutput") is not None:
        import capo_datazone.types.time_series_data_point_summary_form_output_list

        out["latest_time_series_data_point_forms_output"] = (
            capo_datazone.types.time_series_data_point_summary_form_output_list._deserialize_json(
                data["latestTimeSeriesDataPointFormsOutput"]
            )
        )
    if data.get("predictionConfiguration") is not None:
        import capo_datazone.types.prediction_configuration

        out["prediction_configuration"] = (
            capo_datazone.types.prediction_configuration._deserialize_json(
                data["predictionConfiguration"]
            )
        )
    return out


def _redact_sensitive(value: CreateAssetRevisionOutput) -> dict[str, Any]:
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
    if "read_only_forms_output" in value:
        import capo_datazone.types.form_output_list

        out["read_only_forms_output"] = (
            capo_datazone.types.form_output_list._redact_sensitive(
                value["read_only_forms_output"]
            )
        )
    return out
