"""Generated from Smithy shape ``com.amazonaws.clouddirectory#GetObjectInformationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_identifier
    import capo_clouddirectory.types.schema_facet_list


class GetObjectInformationResponse(TypedDict, closed=True):
    schema_facets: NotRequired[
        "capo_clouddirectory.types.schema_facet_list.SchemaFacetList"
    ]
    """<p>The facets attached to the specified object. Although the response does not include minor version information, the most recently applied minor version of each Facet is in effect. See <a>GetAppliedSchemaVersion</a> for details.</p>"""
    object_identifier: NotRequired[
        "capo_clouddirectory.types.object_identifier.ObjectIdentifier"
    ]
    """<p>The <code>ObjectIdentifier</code> of the specified object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetObjectInformationResponse:
    out: GetObjectInformationResponse = {}  # type: ignore[typeddict-item]
    if data.get("SchemaFacets") is not None:
        import capo_clouddirectory.types.schema_facet_list

        out["schema_facets"] = (
            capo_clouddirectory.types.schema_facet_list._deserialize_json(
                data["SchemaFacets"]
            )
        )
    if data.get("ObjectIdentifier") is not None:
        out["object_identifier"] = data["ObjectIdentifier"]
    return out
