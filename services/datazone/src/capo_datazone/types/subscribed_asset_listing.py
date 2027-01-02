"""Generated from Smithy shape ``com.amazonaws.datazone#SubscribedAssetListing``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.asset_id
    import capo_datazone.types.asset_scope
    import capo_datazone.types.detailed_glossary_terms
    import capo_datazone.types.forms
    import capo_datazone.types.permissions
    import capo_datazone.types.revision
    import capo_datazone.types.type_name


class SubscribedAssetListing(TypedDict, closed=True):
    entity_id: NotRequired["capo_datazone.types.asset_id.AssetId"]
    """<p>The identifier of the published asset for which the subscription grant is created.</p>"""
    entity_revision: NotRequired["capo_datazone.types.revision.Revision"]
    """<p>The revision of the published asset for which the subscription grant is created.</p>"""
    entity_type: NotRequired["capo_datazone.types.type_name.TypeName"]
    """<p>The type of the published asset for which the subscription grant is created.</p>"""
    forms: NotRequired["capo_datazone.types.forms.Forms"]
    """<p>The forms attached to the published asset for which the subscription grant is created.</p>"""
    glossary_terms: NotRequired[
        "capo_datazone.types.detailed_glossary_terms.DetailedGlossaryTerms"
    ]
    """<p>The glossary terms attached to the published asset for which the subscription grant is created.</p>"""
    asset_scope: NotRequired["capo_datazone.types.asset_scope.AssetScope"]
    """<p>The asset scope of the subscribed asset listing.</p>"""
    permissions: NotRequired["capo_datazone.types.permissions.Permissions"]
    """<p>The asset permissions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SubscribedAssetListing:
    out: SubscribedAssetListing = {}  # type: ignore[typeddict-item]
    if data.get("entityId") is not None:
        out["entity_id"] = data["entityId"]
    if data.get("entityRevision") is not None:
        out["entity_revision"] = data["entityRevision"]
    if data.get("entityType") is not None:
        out["entity_type"] = data["entityType"]
    if data.get("forms") is not None:
        out["forms"] = data["forms"]
    if data.get("glossaryTerms") is not None:
        import capo_datazone.types.detailed_glossary_terms

        out["glossary_terms"] = (
            capo_datazone.types.detailed_glossary_terms._deserialize_json(
                data["glossaryTerms"]
            )
        )
    if data.get("assetScope") is not None:
        import capo_datazone.types.asset_scope

        out["asset_scope"] = capo_datazone.types.asset_scope._deserialize_json(
            data["assetScope"]
        )
    if data.get("permissions") is not None:
        import capo_datazone.types.permissions

        out["permissions"] = capo_datazone.types.permissions._deserialize_json(
            data["permissions"]
        )
    return out


def _redact_sensitive(value: SubscribedAssetListing) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "glossary_terms" in value:
        import capo_datazone.types.detailed_glossary_terms

        out["glossary_terms"] = (
            capo_datazone.types.detailed_glossary_terms._redact_sensitive(
                value["glossary_terms"]
            )
        )
    return out
