"""Generated from Smithy shape ``com.amazonaws.glue#CreateUserDefinedFunctionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.name_string
    import capo_glue.types.user_defined_function_input


class CreateUserDefinedFunctionRequest(TypedDict, closed=True):
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the Data Catalog in which to create the function. If none is provided, the Amazon Web Services account ID is used by default.</p>"""
    database_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the catalog database in which to create the function.</p>"""
    function_input: (
        "capo_glue.types.user_defined_function_input.UserDefinedFunctionInput"
    )
    """<p>A <code>FunctionInput</code> object that defines the function to create in the Data Catalog.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateUserDefinedFunctionRequest) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    out["DatabaseName"] = value["database_name"]
    import capo_glue.types.user_defined_function_input

    out["FunctionInput"] = (
        capo_glue.types.user_defined_function_input._serialize_aws_json_1_1(
            value["function_input"]
        )
    )
    return out
