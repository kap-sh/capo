"""Generated from Smithy shape ``com.amazonaws.kendra#Search``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.boolean


class Search(TypedDict, closed=True):
    facetable: "capo_kendra.types.boolean.Boolean"
    """<p>Indicates that the field can be used to create search facets, a count of results for each value in the field. The default is <code>false</code> .</p>"""
    searchable: "capo_kendra.types.boolean.Boolean"
    """<p>Determines whether the field is used in the search. If the <code>Searchable</code> field is <code>true</code>, you can use relevance tuning to manually tune how Amazon Kendra weights the field in the search. The default is <code>true</code> for string fields and <code>false</code> for number and date fields.</p>"""
    displayable: "capo_kendra.types.boolean.Boolean"
    """<p>Determines whether the field is returned in the query response. The default is <code>true</code>.</p>"""
    sortable: "capo_kendra.types.boolean.Boolean"
    """<p>Determines whether the field can be used to sort the results of a query. If you specify sorting on a field that does not have <code>Sortable</code> set to <code>true</code>, Amazon Kendra returns an exception. The default is <code>false</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Search) -> dict:
    out: dict = {}
    out["Facetable"] = value.get("facetable", False)
    out["Searchable"] = value.get("searchable", False)
    out["Displayable"] = value.get("displayable", False)
    out["Sortable"] = value.get("sortable", False)
    return out


def _deserialize_aws_json_1_1(data: dict) -> Search:
    out: Search = {}  # type: ignore[typeddict-item]
    if data.get("Facetable") is not None:
        out["facetable"] = data["Facetable"]
    else:
        out["facetable"] = False
    if data.get("Searchable") is not None:
        out["searchable"] = data["Searchable"]
    else:
        out["searchable"] = False
    if data.get("Displayable") is not None:
        out["displayable"] = data["Displayable"]
    else:
        out["displayable"] = False
    if data.get("Sortable") is not None:
        out["sortable"] = data["Sortable"]
    else:
        out["sortable"] = False
    return out
