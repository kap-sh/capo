"""Generated from Smithy shape ``com.amazonaws.timestreamquery#TargetConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_timestream_query.errors import DeserializationError

if TYPE_CHECKING:
    import capo_timestream_query.types.timestream_configuration


class TargetConfiguration(TypedDict, closed=True):
    timestream_configuration: (
        "capo_timestream_query.types.timestream_configuration.TimestreamConfiguration"
    )
    """<p>Configuration needed to write data into the Timestream database and table.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TargetConfiguration) -> dict:
    out: dict = {}
    import capo_timestream_query.types.timestream_configuration

    out["TimestreamConfiguration"] = (
        capo_timestream_query.types.timestream_configuration._serialize_aws_json_1_0(
            value["timestream_configuration"]
        )
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> TargetConfiguration:
    out: TargetConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("TimestreamConfiguration") is not None:
        import capo_timestream_query.types.timestream_configuration

        out["timestream_configuration"] = (
            capo_timestream_query.types.timestream_configuration._deserialize_aws_json_1_0(
                data["TimestreamConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "TargetConfiguration.timestream_configuration required"
        )
    return out
