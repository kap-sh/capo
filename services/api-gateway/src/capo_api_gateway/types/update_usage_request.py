"""Generated from Smithy shape ``com.amazonaws.apigateway#UpdateUsageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_patch_operation
    import capo_api_gateway.types.string


class UpdateUsageRequest(TypedDict, closed=True):
    usage_plan_id: "capo_api_gateway.types.string.String"
    """<p>The Id of the usage plan associated with the usage data.</p>"""
    key_id: "capo_api_gateway.types.string.String"
    """<p>The identifier of the API key associated with the usage plan in which a temporary extension is granted to the remaining quota.</p>"""
    patch_operations: NotRequired[
        "capo_api_gateway.types.list_of_patch_operation.ListOfPatchOperation"
    ]
    """<p>For more information about supported patch operations, see <a href="https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html">Patch Operations</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateUsageRequest) -> dict:
    out: dict = {}
    if "patch_operations" in value:
        import capo_api_gateway.types.list_of_patch_operation

        out["patchOperations"] = (
            capo_api_gateway.types.list_of_patch_operation.serialize_json(
                value["patch_operations"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateUsageRequest:
    out: UpdateUsageRequest = {}  # type: ignore[typeddict-item]
    if data.get("usagePlanId") is not None:
        out["usage_plan_id"] = data["usagePlanId"]
    else:
        out["usage_plan_id"] = ""
    if data.get("keyId") is not None:
        out["key_id"] = data["keyId"]
    else:
        out["key_id"] = ""
    if data.get("patchOperations") is not None:
        import capo_api_gateway.types.list_of_patch_operation

        out["patch_operations"] = (
            capo_api_gateway.types.list_of_patch_operation.deserialize_json(
                data["patchOperations"]
            )
        )
    return out
