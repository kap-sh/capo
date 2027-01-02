"""Generated from Smithy shape ``com.amazonaws.odb#ListExadbVmClustersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_id_or_arn


class ListExadbVmClustersInput(TypedDict, closed=True):
    exascale_db_storage_vault_id: NotRequired[
        "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    ]
    """<p>The unique identifier of the Exascale storage vault to list the associated Exascale VM clusters.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output.</p>"""
    next_token: NotRequired["str"]
    """<p>The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListExadbVmClustersInput) -> dict:
    out: dict = {}
    if "exascale_db_storage_vault_id" in value:
        out["exascaleDbStorageVaultId"] = value["exascale_db_storage_vault_id"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
