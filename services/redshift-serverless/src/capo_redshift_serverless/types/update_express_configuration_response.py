"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#UpdateExpressConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_redshift_serverless.errors import DeserializationError

if TYPE_CHECKING:
    import capo_redshift_serverless.types.express_configuration


class UpdateExpressConfigurationResponse(TypedDict, closed=True):
    express_configuration: (
        "capo_redshift_serverless.types.express_configuration.ExpressConfiguration"
    )
    """<p>The updated configuration of Amazon Redshift Serverless with express configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateExpressConfigurationResponse:
    out: UpdateExpressConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("expressConfiguration") is not None:
        import capo_redshift_serverless.types.express_configuration

        out["express_configuration"] = (
            capo_redshift_serverless.types.express_configuration._deserialize_aws_json_1_1(
                data["expressConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateExpressConfigurationResponse.express_configuration required"
        )
    return out
