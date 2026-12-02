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
def serialize_aws_json_1_1(value: UpdateExpressConfigurationResponse) -> dict:
    out: dict = {}
    import capo_redshift_serverless.types.express_configuration

    out["expressConfiguration"] = (
        capo_redshift_serverless.types.express_configuration.serialize_aws_json_1_1(
            value["express_configuration"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateExpressConfigurationResponse:
    out: UpdateExpressConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("expressConfiguration") is not None:
        import capo_redshift_serverless.types.express_configuration

        out["express_configuration"] = (
            capo_redshift_serverless.types.express_configuration.deserialize_aws_json_1_1(
                data["expressConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateExpressConfigurationResponse.express_configuration required"
        )
    return out
