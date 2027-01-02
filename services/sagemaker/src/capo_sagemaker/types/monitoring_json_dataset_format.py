"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringJsonDatasetFormat``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.boolean


class MonitoringJsonDatasetFormat(TypedDict, closed=True):
    line: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p>Indicates if the file should be read as a JSON object per line. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MonitoringJsonDatasetFormat) -> dict:
    out: dict = {}
    if "line" in value:
        out["Line"] = value["line"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> MonitoringJsonDatasetFormat:
    out: MonitoringJsonDatasetFormat = {}  # type: ignore[typeddict-item]
    if data.get("Line") is not None:
        out["line"] = data["Line"]
    return out
