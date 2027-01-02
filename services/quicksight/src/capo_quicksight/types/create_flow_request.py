"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateFlowRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.account_id
    import capo_quicksight.types.create_flow_request_client_token_string
    import capo_quicksight.types.flow_description_input
    import capo_quicksight.types.permissions_list
    import capo_quicksight.types.sensitive_document
    import capo_quicksight.types.title_input


class CreateFlowRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.account_id.AccountId"
    """<p>The ID of the Amazon Web Services account where you want to create the flow.</p>"""
    name: "capo_quicksight.types.title_input.TitleInput"
    """<p>The display name for the flow.</p>"""
    description: NotRequired[
        "capo_quicksight.types.flow_description_input.FlowDescriptionInput"
    ]
    """<p>The description for the flow.</p>"""
    flow_definition: "capo_quicksight.types.sensitive_document.SensitiveDocument"
    """<p>The definition of the flow, specifying the steps and configurations. This is the flow definition in Quick Flow's internal format. The format is subject to change.</p> <note> <p>Always derive or depend on the flow definition from the <code>DescribeFlow</code> operation to ensure you are working with the latest format.</p> </note>"""
    permissions: NotRequired["capo_quicksight.types.permissions_list.PermissionsList"]
    """<p>Initial permissions for the flow. If omitted, the flow is created without any permissions.</p>"""
    client_token: NotRequired[
        "capo_quicksight.types.create_flow_request_client_token_string.CreateFlowRequestClientTokenString"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateFlowRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    out["FlowDefinition"] = value["flow_definition"]
    if "permissions" in value:
        import capo_quicksight.types.permissions_list

        out["Permissions"] = capo_quicksight.types.permissions_list._serialize_json(
            value["permissions"]
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def _redact_sensitive(value: CreateFlowRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "flow_definition" in value:
        out["flow_definition"] = "*** Sensitive Data Redacted ***"
    return out
