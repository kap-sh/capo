"""Generated from Smithy shape ``com.amazonaws.connect#DeleteTestCaseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id_or_arn
    import capo_connect.types.test_case_id


class DeleteTestCaseRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id_or_arn.InstanceIdOrArn"
    """<p>The identifier of the Amazon Connect instance.</p>"""
    test_case_id: "capo_connect.types.test_case_id.TestCaseId"
    """<p>The identifier of the test case to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteTestCaseRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteTestCaseRequest:
    out: DeleteTestCaseRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("TestCaseId") is not None:
        out["test_case_id"] = data["TestCaseId"]
    else:
        out["test_case_id"] = ""
    return out
