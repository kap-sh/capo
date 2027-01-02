"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsApiGatewayEndpointConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string_list


class AwsApiGatewayEndpointConfiguration(TypedDict, closed=True):
    types: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>A list of endpoint types for the REST API.</p> <p>For an edge-optimized API, the endpoint type is <code>EDGE</code>. For a Regional API, the endpoint type is <code>REGIONAL</code>. For a private API, the endpoint type is <code>PRIVATE</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsApiGatewayEndpointConfiguration) -> dict:
    out: dict = {}
    if "types" in value:
        import capo_securityhub.types.non_empty_string_list

        out["Types"] = capo_securityhub.types.non_empty_string_list._serialize_json(
            value["types"]
        )
    return out


def _deserialize_json(data: dict) -> AwsApiGatewayEndpointConfiguration:
    out: AwsApiGatewayEndpointConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Types") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["types"] = capo_securityhub.types.non_empty_string_list._deserialize_json(
            data["Types"]
        )
    return out
