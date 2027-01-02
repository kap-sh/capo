"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetLFTagExpressionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.catalog_id_string
    import capo_lakeformation.types.description_string
    import capo_lakeformation.types.expression
    import capo_lakeformation.types.name_string


class GetLFTagExpressionResponse(TypedDict, closed=True):
    name: NotRequired["capo_lakeformation.types.name_string.NameString"]
    """<p>The name for the LF-Tag expression. </p>"""
    description: NotRequired[
        "capo_lakeformation.types.description_string.DescriptionString"
    ]
    """<p>The description with information about the LF-Tag expression.</p>"""
    catalog_id: NotRequired[
        "capo_lakeformation.types.catalog_id_string.CatalogIdString"
    ]
    """<p>The identifier for the Data Catalog. By default, the account ID in which the LF-Tag expression is saved.</p>"""
    expression: NotRequired["capo_lakeformation.types.expression.Expression"]
    """<p>The body of the LF-Tag expression. It is composed of one or more LF-Tag key-value pairs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLFTagExpressionResponse:
    out: GetLFTagExpressionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CatalogId") is not None:
        out["catalog_id"] = data["CatalogId"]
    if data.get("Expression") is not None:
        import capo_lakeformation.types.expression

        out["expression"] = capo_lakeformation.types.expression._deserialize_json(
            data["Expression"]
        )
    return out
