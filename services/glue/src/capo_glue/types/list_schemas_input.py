"""Generated from Smithy shape ``com.amazonaws.glue#ListSchemasInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.max_results_number
    import capo_glue.types.registry_id
    import capo_glue.types.schema_registry_token_string


class ListSchemasInput(TypedDict, closed=True):
    registry_id: NotRequired["capo_glue.types.registry_id.RegistryId"]
    """<p>A wrapper structure that may contain the registry name and Amazon Resource Name (ARN).</p>"""
    max_results: NotRequired["capo_glue.types.max_results_number.MaxResultsNumber"]
    """<p>Maximum number of results required per page. If the value is not supplied, this will be defaulted to 25 per page.</p>"""
    next_token: NotRequired[
        "capo_glue.types.schema_registry_token_string.SchemaRegistryTokenString"
    ]
    """<p>A continuation token, if this is a continuation call.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListSchemasInput) -> dict:
    out: dict = {}
    if "registry_id" in value:
        import capo_glue.types.registry_id

        out["RegistryId"] = capo_glue.types.registry_id._serialize_aws_json_1_1(
            value["registry_id"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
