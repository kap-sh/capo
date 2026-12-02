"""Generated from Smithy shape ``com.amazonaws.emr#GetSystemTablesConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.system_tables_platform


class GetSystemTablesConfigurationInput(TypedDict, closed=True):
    platform: NotRequired["capo_emr.types.system_tables_platform.SystemTablesPlatform"]
    """<p>The platform to return. If you omit it, the response includes every platform.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetSystemTablesConfigurationInput) -> dict:
    out: dict = {}
    if "platform" in value:
        import capo_emr.types.system_tables_platform

        out["Platform"] = capo_emr.types.system_tables_platform.serialize_aws_json_1_1(
            value["platform"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetSystemTablesConfigurationInput:
    out: GetSystemTablesConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("Platform") is not None:
        import capo_emr.types.system_tables_platform

        out["platform"] = (
            capo_emr.types.system_tables_platform.deserialize_aws_json_1_1(
                data["Platform"]
            )
        )
    return out
