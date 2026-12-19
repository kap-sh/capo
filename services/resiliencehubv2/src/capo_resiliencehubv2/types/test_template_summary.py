"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.organization_id
    import capo_resiliencehubv2.types.service_owned_arn
    import capo_resiliencehubv2.types.test_template_source
    import capo_resiliencehubv2.types.test_template_test_boundary
    import capo_resiliencehubv2.types.test_template_version_id


class TestTemplateSummary(TypedDict, closed=True):
    test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn"
    """<p>The ARN of the test template.</p>"""
    name: "str"
    """<p>The name of the test template.</p>"""
    description: "str"
    """<p>A description of the test template.</p>"""
    test_boundary: NotRequired[
        "capo_resiliencehubv2.types.test_template_test_boundary.TestTemplateTestBoundary"
    ]
    """<p>The scope of the disruption that the test template simulates.</p>"""
    latest_version: NotRequired[
        "capo_resiliencehubv2.types.test_template_version_id.TestTemplateVersionId"
    ]
    """<p>The latest version of the test template.</p>"""
    source: NotRequired[
        "capo_resiliencehubv2.types.test_template_source.TestTemplateSource"
    ]
    """<p>Where the test template comes from, relative to you.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the test template was created.</p>"""
    sharing_enabled: NotRequired["bool"]
    """<p>Specifies whether the owner shares the test template with their organization. Returned only to the account that owns the template.</p>"""
    organization_id: NotRequired[
        "capo_resiliencehubv2.types.organization_id.OrganizationId"
    ]
    """<p>The identifier of the organization that the test template is shared with. Present only while sharing is enabled.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TestTemplateSummary) -> dict:
    out: dict = {}
    out["testTemplateArn"] = value["test_template_arn"]
    out["name"] = value["name"]
    out["description"] = value["description"]
    if "test_boundary" in value:
        import capo_resiliencehubv2.types.test_template_test_boundary

        out["testBoundary"] = (
            capo_resiliencehubv2.types.test_template_test_boundary.serialize_json(
                value["test_boundary"]
            )
        )
    if "latest_version" in value:
        out["latestVersion"] = value["latest_version"]
    if "source" in value:
        import capo_resiliencehubv2.types.test_template_source

        out["source"] = capo_resiliencehubv2.types.test_template_source.serialize_json(
            value["source"]
        )
    if "created_at" in value:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["createdAt"] = capo_resiliencehubv2.types._prelude.timestamp.serialize_json(
            value["created_at"]
        )
    if "sharing_enabled" in value:
        out["sharingEnabled"] = value["sharing_enabled"]
    if "organization_id" in value:
        out["organizationId"] = value["organization_id"]
    return out


def deserialize_json(data: dict) -> TestTemplateSummary:
    out: TestTemplateSummary = {}  # type: ignore[typeddict-item]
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
    else:
        out["description"] = ""
    if data.get("testBoundary") is not None:
        import capo_resiliencehubv2.types.test_template_test_boundary

        out["test_boundary"] = (
            capo_resiliencehubv2.types.test_template_test_boundary.deserialize_json(
                data["testBoundary"]
            )
        )
    if data.get("latestVersion") is not None:
        out["latest_version"] = data["latestVersion"]
    if data.get("source") is not None:
        import capo_resiliencehubv2.types.test_template_source

        out["source"] = (
            capo_resiliencehubv2.types.test_template_source.deserialize_json(
                data["source"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["created_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["createdAt"]
            )
        )
    if data.get("sharingEnabled") is not None:
        out["sharing_enabled"] = data["sharingEnabled"]
    if data.get("organizationId") is not None:
        out["organization_id"] = data["organizationId"]
    return out
