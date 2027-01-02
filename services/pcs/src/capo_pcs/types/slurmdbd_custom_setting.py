"""Generated from Smithy shape ``com.amazonaws.pcs#SlurmdbdCustomSetting``."""

from typing_extensions import TypedDict


class SlurmdbdCustomSetting(TypedDict, closed=True):
    parameter_name: "str"
    """<p>PCS supports custom SlurmDBD settings for clusters. For more information, see <a href="https://docs.aws.amazon.com/pcs/latest/userguide/slurmdbd-custom-settings.html">Configuring custom SlurmDBD settings in PCS</a> in the <i>PCS User Guide</i>.</p>"""
    parameter_value: "str"
    """<p>The values for the configured SlurmDBD settings.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SlurmdbdCustomSetting) -> dict:
    out: dict = {}
    out["parameterName"] = value["parameter_name"]
    out["parameterValue"] = value["parameter_value"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> SlurmdbdCustomSetting:
    out: SlurmdbdCustomSetting = {}  # type: ignore[typeddict-item]
    if data.get("parameterName") is not None:
        out["parameter_name"] = data["parameterName"]
    else:
        out["parameter_name"] = ""
    if data.get("parameterValue") is not None:
        out["parameter_value"] = data["parameterValue"]
    else:
        out["parameter_value"] = ""
    return out
