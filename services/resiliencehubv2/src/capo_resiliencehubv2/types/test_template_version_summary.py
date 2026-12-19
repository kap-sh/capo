"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.service_owned_arn
    import capo_resiliencehubv2.types.test_template_version_id


class TestTemplateVersionSummary(TypedDict, closed=True):
    test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn"
    """<p>The ARN of the test template.</p>"""
    name: "str"
    """<p>The name of the test template.</p>"""
    description: NotRequired["str"]
    """<p>The description of the test template.</p>"""
    version_description: NotRequired["str"]
    """<p>The description of the changes in this version. Absent when the version has no description.</p>"""
    version_created_at: NotRequired["datetime.datetime"]
    """<p>The date and time that this version was created. Absent for version 1. For version 1, see the <code>createdAt</code> of the test template.</p>"""
    version: NotRequired[
        "capo_resiliencehubv2.types.test_template_version_id.TestTemplateVersionId"
    ]
    """<p>The version number.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TestTemplateVersionSummary) -> dict:
    out: dict = {}
    out["testTemplateArn"] = value["test_template_arn"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "version_description" in value:
        out["versionDescription"] = value["version_description"]
    if "version_created_at" in value:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["versionCreatedAt"] = (
            capo_resiliencehubv2.types._prelude.timestamp.serialize_json(
                value["version_created_at"]
            )
        )
    if "version" in value:
        out["version"] = value["version"]
    return out


def deserialize_json(data: dict) -> TestTemplateVersionSummary:
    out: TestTemplateVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("testTemplateArn") is not None:
        out["test_template_arn"] = data["testTemplateArn"]
    else:
        out["test_template_arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("versionDescription") is not None:
        out["version_description"] = data["versionDescription"]
    if data.get("versionCreatedAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["version_created_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["versionCreatedAt"]
            )
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
