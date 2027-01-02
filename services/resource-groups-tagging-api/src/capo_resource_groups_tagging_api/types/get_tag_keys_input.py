"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#GetTagKeysInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.pagination_token


class GetTagKeysInput(TypedDict, closed=True):
    pagination_token: NotRequired[
        "capo_resource_groups_tagging_api.types.pagination_token.PaginationToken"
    ]
    """<p>Specifies a <code>PaginationToken</code> response value from a previous request to indicate that you want the next page of results. Leave this parameter empty in your initial request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetTagKeysInput) -> dict:
    out: dict = {}
    if "pagination_token" in value:
        out["PaginationToken"] = value["pagination_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetTagKeysInput) -> dict:
    out: dict = {}
    if "pagination_token" in value:
        out["PaginationToken"] = value["pagination_token"]
    return out
