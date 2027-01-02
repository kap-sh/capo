"""Generated from Smithy shape ``com.amazonaws.glue#RegisterConnectionTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glue_resource_arn


class RegisterConnectionTypeResponse(TypedDict, closed=True):
    connection_type_arn: NotRequired[
        "capo_glue.types.glue_resource_arn.GlueResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the registered connection type. This unique identifier can be used to reference the connection type in other Glue operations.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegisterConnectionTypeResponse:
    out: RegisterConnectionTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionTypeArn") is not None:
        out["connection_type_arn"] = data["ConnectionTypeArn"]
    return out
