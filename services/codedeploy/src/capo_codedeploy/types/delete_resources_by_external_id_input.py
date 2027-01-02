"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeleteResourcesByExternalIdInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.external_id


class DeleteResourcesByExternalIdInput(TypedDict, closed=True):
    external_id: NotRequired["capo_codedeploy.types.external_id.ExternalId"]
    """<p>The unique ID of an external resource (for example, a CloudFormation stack ID) that is linked to one or more CodeDeploy resources.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteResourcesByExternalIdInput) -> dict:
    out: dict = {}
    if "external_id" in value:
        out["externalId"] = value["external_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteResourcesByExternalIdInput) -> dict:
    out: dict = {}
    if "external_id" in value:
        out["externalId"] = value["external_id"]
    return out
