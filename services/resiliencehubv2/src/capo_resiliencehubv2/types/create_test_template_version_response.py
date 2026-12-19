"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#CreateTestTemplateVersionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_template


class CreateTestTemplateVersionResponse(TypedDict, closed=True):
    test_template: "capo_resiliencehubv2.types.test_template.TestTemplate"
    """<p>The test template at the new version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateTestTemplateVersionResponse) -> dict:
    out: dict = {}
    import capo_resiliencehubv2.types.test_template

    out["testTemplate"] = capo_resiliencehubv2.types.test_template.serialize_json(
        value["test_template"]
    )
    return out


def deserialize_json(data: dict) -> CreateTestTemplateVersionResponse:
    out: CreateTestTemplateVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("testTemplate") is not None:
        import capo_resiliencehubv2.types.test_template

        out["test_template"] = (
            capo_resiliencehubv2.types.test_template.deserialize_json(
                data["testTemplate"]
            )
        )
    else:
        raise DeserializationError(
            "CreateTestTemplateVersionResponse.test_template required"
        )
    return out


def redact_sensitive(value: CreateTestTemplateVersionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "test_template" in value:
        import capo_resiliencehubv2.types.test_template

        out["test_template"] = (
            capo_resiliencehubv2.types.test_template.redact_sensitive(
                value["test_template"]
            )
        )
    return out
