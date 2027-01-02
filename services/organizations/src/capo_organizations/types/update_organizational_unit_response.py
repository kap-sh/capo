"""Generated from Smithy shape ``com.amazonaws.organizations#UpdateOrganizationalUnitResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.organizational_unit


class UpdateOrganizationalUnitResponse(TypedDict, closed=True):
    organizational_unit: NotRequired[
        "capo_organizations.types.organizational_unit.OrganizationalUnit"
    ]
    """<p>A structure that contains the details about the specified OU, including its new name.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateOrganizationalUnitResponse:
    out: UpdateOrganizationalUnitResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationalUnit") is not None:
        import capo_organizations.types.organizational_unit

        out["organizational_unit"] = (
            capo_organizations.types.organizational_unit._deserialize_aws_json_1_1(
                data["OrganizationalUnit"]
            )
        )
    return out
