"""Generated from Smithy shape ``com.amazonaws.connecthealth#CreateWebAppConfiguration``."""

from typing_extensions import TypedDict


class CreateWebAppConfiguration(TypedDict, closed=True):
    ehr_role: "str"
    """<p>ARN of the IAM role used for EHR operations.</p>"""
    idc_instance_id: "str"
    """<p>The Identity Center instance ID to use for creating the application.</p>"""
    idc_region: "str"
    """<p>The AWS region where Identity Center is configured.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateWebAppConfiguration) -> dict:
    out: dict = {}
    out["ehrRole"] = value["ehr_role"]
    out["idcInstanceId"] = value["idc_instance_id"]
    out["idcRegion"] = value["idc_region"]
    return out
