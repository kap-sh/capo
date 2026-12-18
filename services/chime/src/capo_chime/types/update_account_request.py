"""Generated from Smithy shape ``com.amazonaws.chime#UpdateAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.account_name
    import capo_chime.types.license
    import capo_chime.types.non_empty_string


class UpdateAccountRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Chime account ID.</p>"""
    name: NotRequired["capo_chime.types.account_name.AccountName"]
    """<p>The new name for the specified Amazon Chime account.</p>"""
    default_license: NotRequired["capo_chime.types.license.License"]
    """<p>The default license applied when you add users to an Amazon Chime account.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAccountRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "default_license" in value:
        import capo_chime.types.license

        out["DefaultLicense"] = capo_chime.types.license.serialize_json(
            value["default_license"]
        )
    return out


def deserialize_json(data: dict) -> UpdateAccountRequest:
    out: UpdateAccountRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("DefaultLicense") is not None:
        import capo_chime.types.license

        out["default_license"] = capo_chime.types.license.deserialize_json(
            data["DefaultLicense"]
        )
    return out
