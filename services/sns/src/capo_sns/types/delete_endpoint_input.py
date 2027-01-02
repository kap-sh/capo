"""Generated from Smithy shape ``com.amazonaws.sns#DeleteEndpointInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.string


class DeleteEndpointInput(TypedDict, closed=True):
    endpoint_arn: "capo_sns.types.string.String"
    """<p> <code>EndpointArn</code> of endpoint to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteEndpointInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}EndpointArn", str(value["endpoint_arn"])))
