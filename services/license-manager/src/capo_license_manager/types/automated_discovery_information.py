"""Generated from Smithy shape ``com.amazonaws.licensemanager#AutomatedDiscoveryInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.date_time


class AutomatedDiscoveryInformation(TypedDict, closed=True):
    last_run_time: NotRequired["capo_license_manager.types.date_time.DateTime"]
    """<p>Time that automated discovery last ran.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutomatedDiscoveryInformation:
    out: AutomatedDiscoveryInformation = {}  # type: ignore[typeddict-item]
    if data.get("LastRunTime") is not None:
        import capo_license_manager.types.date_time

        out["last_run_time"] = (
            capo_license_manager.types.date_time._deserialize_aws_json_1_1(
                data["LastRunTime"]
            )
        )
    return out
