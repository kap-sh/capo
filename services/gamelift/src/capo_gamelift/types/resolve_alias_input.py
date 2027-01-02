"""Generated from Smithy shape ``com.amazonaws.gamelift#ResolveAliasInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.alias_id_or_arn


class ResolveAliasInput(TypedDict, closed=True):
    alias_id: NotRequired["capo_gamelift.types.alias_id_or_arn.AliasIdOrArn"]
    """<p>The unique identifier of the alias that you want to retrieve a fleet ID for. You can use either the alias ID or ARN value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResolveAliasInput) -> dict:
    out: dict = {}
    if "alias_id" in value:
        out["AliasId"] = value["alias_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResolveAliasInput) -> dict:
    out: dict = {}
    if "alias_id" in value:
        out["AliasId"] = value["alias_id"]
    return out
