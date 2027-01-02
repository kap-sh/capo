"""Generated from Smithy shape ``com.amazonaws.emr#GetSystemTablesConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.system_tables_platform


class GetSystemTablesConfigurationInput(TypedDict, closed=True):
    platform: NotRequired["capo_emr.types.system_tables_platform.SystemTablesPlatform"]
    """<p>The platform to return. If you omit it, the response includes every platform.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetSystemTablesConfigurationInput) -> dict:
    out: dict = {}
    if "platform" in value:
        import capo_emr.types.system_tables_platform

        out["Platform"] = capo_emr.types.system_tables_platform._serialize_aws_json_1_1(
            value["platform"]
        )
    return out
