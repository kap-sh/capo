"""Generated from Smithy shape ``com.amazonaws.cloudsearch#IndexDocumentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudsearch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudsearch.types.field_name_list


class IndexDocumentsResponse(TypedDict, closed=True):
    field_names: NotRequired["capo_cloudsearch.types.field_name_list.FieldNameList"]
    """<p>The names of the fields that are currently being indexed.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> IndexDocumentsResponse:
    out: IndexDocumentsResponse = {}  # type: ignore[typeddict-item]
    child_field_names = el.find("FieldNames")
    if child_field_names is not None:
        import capo_cloudsearch.types.field_name_list

        out["field_names"] = capo_cloudsearch.types.field_name_list._deserialize_query(
            child_field_names
        )
    return out
