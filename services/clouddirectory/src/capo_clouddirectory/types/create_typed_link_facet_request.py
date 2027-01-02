"""Generated from Smithy shape ``com.amazonaws.clouddirectory#CreateTypedLinkFacetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn
    import capo_clouddirectory.types.typed_link_facet


class CreateTypedLinkFacetRequest(TypedDict, closed=True):
    schema_arn: "capo_clouddirectory.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) that is associated with the schema. For more information, see <a>arns</a>.</p>"""
    facet: "capo_clouddirectory.types.typed_link_facet.TypedLinkFacet"
    """<p> <a>Facet</a> structure that is associated with the typed link facet.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateTypedLinkFacetRequest) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.typed_link_facet

    out["Facet"] = capo_clouddirectory.types.typed_link_facet._serialize_json(
        value["facet"]
    )
    return out
