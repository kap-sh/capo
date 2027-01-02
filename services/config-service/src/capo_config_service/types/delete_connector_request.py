"""Generated from Smithy shape ``com.amazonaws.configservice#DeleteConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.amazon_resource_name


class DeleteConnectorRequest(TypedDict, closed=True):
    arn: "capo_config_service.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the connector that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteConnectorRequest) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    return out
