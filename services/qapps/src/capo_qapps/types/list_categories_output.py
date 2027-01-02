"""Generated from Smithy shape ``com.amazonaws.qapps#ListCategoriesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.categories_list


class ListCategoriesOutput(TypedDict, closed=True):
    categories: NotRequired["capo_qapps.types.categories_list.CategoriesList"]
    """<p>The categories of a Amazon Q Business application environment instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCategoriesOutput:
    out: ListCategoriesOutput = {}  # type: ignore[typeddict-item]
    if data.get("categories") is not None:
        import capo_qapps.types.categories_list

        out["categories"] = capo_qapps.types.categories_list._deserialize_json(
            data["categories"]
        )
    return out
