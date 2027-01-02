"""Generated from Smithy shape ``com.amazonaws.datapipeline#Query``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_data_pipeline.types.selector_list


class Query(TypedDict, closed=True):
    selectors: NotRequired["capo_data_pipeline.types.selector_list.SelectorList"]
    """<p>List of selectors that define the query. An object must satisfy all of the selectors to match the query.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Query) -> dict:
    out: dict = {}
    if "selectors" in value:
        import capo_data_pipeline.types.selector_list

        out["selectors"] = (
            capo_data_pipeline.types.selector_list._serialize_aws_json_1_1(
                value["selectors"]
            )
        )
    return out
