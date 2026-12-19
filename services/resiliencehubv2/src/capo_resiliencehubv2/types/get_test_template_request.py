"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#GetTestTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.service_owned_arn
    import capo_resiliencehubv2.types.test_template_version_id


class GetTestTemplateRequest(TypedDict, closed=True):
    test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn"
    """<p>The ARN of the test template to retrieve.</p>"""
    test_template_version: NotRequired[
        "capo_resiliencehubv2.types.test_template_version_id.TestTemplateVersionId"
    ]
    """<p>The version of the test template to retrieve. If you don't specify a version, the operation returns the latest version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTestTemplateRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetTestTemplateRequest:
    out: GetTestTemplateRequest = {}  # type: ignore[typeddict-item]
    if data.get("testTemplateArn") is not None:
        out["test_template_arn"] = data["testTemplateArn"]
    else:
        out["test_template_arn"] = ""
    if data.get("testTemplateVersion") is not None:
        out["test_template_version"] = data["testTemplateVersion"]
    return out
