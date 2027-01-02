"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#ReportOutputConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_arc_region_switch.errors import DeserializationError, SerializationError
from capo_arc_region_switch.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_arc_region_switch.types.s3_report_output_configuration


class ReportOutputConfigurationS3ConfigurationMember(TypedDict, closed=True):
    s3Configuration: "capo_arc_region_switch.types.s3_report_output_configuration.S3ReportOutputConfiguration"


ReportOutputConfiguration: TypeAlias = (
    ReportOutputConfigurationS3ConfigurationMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReportOutputConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ReportOutputConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3Configuration" in value:
        import capo_arc_region_switch.types.s3_report_output_configuration

        return {
            "s3Configuration": capo_arc_region_switch.types.s3_report_output_configuration._serialize_aws_json_1_0(
                value["s3Configuration"]
            )
        }
    else:
        raise SerializationError("ReportOutputConfiguration: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> ReportOutputConfiguration:
    if data.get("s3Configuration") is not None:
        import capo_arc_region_switch.types.s3_report_output_configuration

        return {
            "s3Configuration": capo_arc_region_switch.types.s3_report_output_configuration._deserialize_aws_json_1_0(
                data["s3Configuration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ReportOutputConfiguration: no recognized variant key"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ReportOutputConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ReportOutputConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3Configuration" in value:
        import capo_arc_region_switch.types.s3_report_output_configuration

        return {
            "s3Configuration": capo_arc_region_switch.types.s3_report_output_configuration._serialize_cbor(
                value["s3Configuration"]
            )
        }
    else:
        raise SerializationError("ReportOutputConfiguration: no variant present")


def _deserialize_cbor(data: dict) -> ReportOutputConfiguration:
    if data.get("s3Configuration") is not None:
        import capo_arc_region_switch.types.s3_report_output_configuration

        return {
            "s3Configuration": capo_arc_region_switch.types.s3_report_output_configuration._deserialize_cbor(
                data["s3Configuration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ReportOutputConfiguration: no recognized variant key"
        )
