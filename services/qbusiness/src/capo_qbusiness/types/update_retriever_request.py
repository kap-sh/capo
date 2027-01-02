"""Generated from Smithy shape ``com.amazonaws.qbusiness#UpdateRetrieverRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.retriever_configuration
    import capo_qbusiness.types.retriever_id
    import capo_qbusiness.types.retriever_name
    import capo_qbusiness.types.role_arn


class UpdateRetrieverRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of your Amazon Q Business application.</p>"""
    retriever_id: "capo_qbusiness.types.retriever_id.RetrieverId"
    """<p>The identifier of your retriever.</p>"""
    configuration: NotRequired[
        "capo_qbusiness.types.retriever_configuration.RetrieverConfiguration"
    ]
    display_name: NotRequired["capo_qbusiness.types.retriever_name.RetrieverName"]
    """<p>The name of your retriever.</p>"""
    role_arn: NotRequired["capo_qbusiness.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role with permission to access the retriever and required resources. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateRetrieverRequest) -> dict:
    out: dict = {}
    if "configuration" in value:
        import capo_qbusiness.types.retriever_configuration

        out["configuration"] = (
            capo_qbusiness.types.retriever_configuration._serialize_json(
                value["configuration"]
            )
        )
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    return out
